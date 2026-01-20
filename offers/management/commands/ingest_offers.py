import csv
import os
import logging
from datetime import datetime

from django.core.management.base import BaseCommand
from django.conf import settings
from django.db import transaction

from offers.serializers import OfferDataSerializer
from users.models import User

audit_logger = logging.getLogger('audit_logger')
logger = logging.getLogger(__name__)

class Command(BaseCommand):
    help = 'Ingests offer data from a C-Hire CSV file.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            help='Path to the C-Hire CSV file.',
            default=os.path.join(settings.BASE_DIR, 'c_hire_offers.csv')
        )

    def handle(self, *args, **options):
        file_path = options['file']
        self.stdout.write(f"Starting offer data ingestion from {file_path}")
        audit_logger.info(f"Offer data ingestion started from {file_path}")

        if not os.path.exists(file_path):
            self.stderr.write(self.style.ERROR(f"CSV file not found at {file_path}"))
            audit_logger.error(f"Offer data ingestion failed: CSV file not found at {file_path}")
            return

        ingested_count = 0
        updated_count = 0
        failed_count = 0
        
        with open(file_path, mode='r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row_num, row in enumerate(reader, 1):
                try:
                    # Assuming CSV headers match serializer fields
                    # Convert date strings to date objects if necessary
                    if 'offer_date' in row and row['offer_date']:
                        row['offer_date'] = datetime.strptime(row['offer_date'], '%Y-%m-%d').date()
                    if 'start_date' in row and row['start_date']:
                        row['start_date'] = datetime.strptime(row['start_date'], '%Y-%m-%d').date()

                    # Check for 'Offer Accepted' status (AC 1.2)
                    if row.get('status', '').lower() != 'accepted':
                        logger.info(f"Skipping offer {row.get('offer_id_c_hire')} due to non-accepted status: {row.get('status')}")
                        continue

                    # Attempt to link candidate by email
                    candidate_email = row.pop('candidate_email', None) # Remove email from data as it's not an OfferData field
                    
                    data_to_serialize = row.copy() # Use a copy to pass to serializer
                    
                    candidate_obj = None
                    if candidate_email:
                        try:
                            candidate_obj = User.objects.get(email=candidate_email)
                        except User.DoesNotExist:
                            logger.warning(f"Candidate with email {candidate_email} not found for offer {row.get('offer_id_c_hire')}. Creating offer data without candidate link.")
                    
                    data_to_serialize['candidate'] = candidate_obj.id if candidate_obj else None


                    serializer = OfferDataSerializer(data=data_to_serialize)
                    
                    if serializer.is_valid():
                        offer_id_c_hire = serializer.validated_data.get('offer_id_c_hire')
                        
                        # Check if offer already exists to update or create
                        existing_offer = None
                        try:
                            existing_offer = OfferData.objects.get(offer_id_c_hire=offer_id_c_hire)
                        except OfferData.DoesNotExist:
                            pass # New offer

                        with transaction.atomic(): # Ensure atomicity
                            if existing_offer:
                                # Update existing offer
                                offer_data = serializer.update(existing_offer, serializer.validated_data)
                                updated_count += 1
                                audit_logger.info(f"Updated existing offer data: {offer_id_c_hire}")
                            else:
                                # Create new offer
                                offer_data = serializer.save()
                                ingested_count += 1
                                audit_logger.info(f"Ingested new offer data: {offer_id_c_hire}")
                                
                    else:
                        failed_count += 1
                        self.stderr.write(self.style.WARNING(f"Row {row_num}: Failed to validate offer data for {row.get('offer_id_c_hire', 'N/A')}. Errors: {serializer.errors}"))
                        audit_logger.warning(f"Failed to validate offer data from CSV (row {row_num}). Errors: {serializer.errors}")

                except Exception as e:
                    failed_count += 1
                    self.stderr.write(self.style.ERROR(f"Row {row_num}: An unexpected error occurred: {e}"))
                    audit_logger.error(f"Unexpected error during offer ingestion from CSV (row {row_num}): {e}", exc_info=True)

        self.stdout.write(self.style.SUCCESS(f"Offer data ingestion finished. Ingested: {ingested_count}, Updated: {updated_count}, Failed: {failed_count}"))
        audit_logger.info(f"Offer data ingestion finished. Ingested: {ingested_count}, Updated: {updated_count}, Failed: {failed_count}")
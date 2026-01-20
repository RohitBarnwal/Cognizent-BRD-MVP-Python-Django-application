# Mexico Global Onboarding System - Monolithic Backend/Frontend

This directory contains the monolithic Django application for the Mexico Global Onboarding (ONB) System, serving both backend APIs and templated frontend pages.

## Setup Instructions

**1. Navigate to the backend directory:**
```bash
cd apps/backend
```

**2. Create and activate a Python virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```
*(If `requirements.txt` is missing or outdated, you can generate it first by running `pip install django djangorestframework djangorestframework-simplejwt` and then `pip freeze > requirements.txt`)*

**4. Run database migrations:**
```bash
python manage.py makemigrations users offers forms post_joining # Create migrations for custom apps
python manage.py migrate                # Apply all migrations
```

**5. Create a Superuser (for Admin panel and testing privileged APIs):**
```bash
python manage.py shell -c "from users.models import User; User.objects.create_superuser('admin@example.com', password='adminpassword', first_name='Admin', last_name='User')"
```
*(This command programmatically creates a superuser with email `admin@example.com` and password `adminpassword`.)*

## Running the Development Server

To start the Django development server:
```bash
python manage.py runserver
```
Once the server is running, you can access the homepage at `http://localhost:8000/` and interact with the templated frontend. All API endpoints are available under `/v1/` as before.

## API Endpoints for Testing

All API endpoints are prefixed with `/v1/`.

**1. User Registration (POST)**
*   **URL**: `http://localhost:8000/v1/register/`
*   **Method**: `POST`
*   **Body (JSON)**:
    ```json
    {
        "email": "candidate@example.com",
        "first_name": "John",
        "last_name": "Doe",
        "password": "strong_password123",
        "password2": "strong_password123",
        "language_preference": "en",
        "role": "candidate"
    }
    ```
*   **Expected Response**: `201 Created` with a success message.

**2. Obtain JWT Token (Login) (POST)**
*   **URL**: `http://localhost:8000/v1/token/`
*   **Method**: `POST`
*   **Body (JSON)**: Use credentials of a registered user (e.g., `admin@example.com` / `adminpassword` or `candidate@example.com` / `strong_password123`).
    ```json
    {
        "email": "admin@example.com",
        "password": "adminpassword"
    }
    ```
*   **Expected Response**: `200 OK` with `access` and `refresh` tokens.

**3. Refresh JWT Token (POST)**
*   **URL**: `http://localhost:8000/v1/token/refresh/`
*   **Method**: `POST`
*   **Body (JSON)**: Use the `refresh` token obtained from the login endpoint.
    ```json
    {
        "refresh": "YOUR_REFRESH_TOKEN_HERE"
    }
    ```
*   **Expected Response**: `200 OK` with a new `access` token.

**4. Verify JWT Token (POST)**
*   **URL**: `http://localhost:8000/v1/token/verify/`
*   **Method**: `POST`
*   **Body (JSON)**: Use an `access` token.
    ```json
    {
        "token": "YOUR_ACCESS_TOKEN_HERE"
    }
    ```
*   **Expected Response**: `200 OK` (if valid), `401 Unauthorized` (if invalid/expired).

**5. Update User Status (PATCH)**
*   **URL**: `http://localhost:8000/v1/users/<user_uuid>/status/`
*   **Method**: `PATCH`
*   **Permissions**: Requires an authenticated user with `is_admin=True` (e.g., the superuser). Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Body (JSON)**:
    ```json
    {
        "onboarding_status": "completed"
    }
    ```
*   **Expected Response**: `200 OK` with a success message.
    *(To get `<user_uuid>`, you can register a user, or inspect the database/admin panel.)*

**6. Ingest Offer Data (POST)**
*   **URL**: `http://localhost:8000/v1/offers/ingest/`
*   **Method**: `POST`
*   **Permissions**: Requires an authenticated user with `is_admin=True`. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Body (JSON)**:
    ```json
    {
        "offer_id_c_hire": "NEW_OFFER_ID_001",
        "requisition_id": "REQ_XYZ_001",
        "status": "accepted",
        "offer_date": "2025-01-25",
        "start_date": "2025-03-01",
        "hire_type": "Permanent",
        "candidate_email": "candidate1@example.com"
    }
    ```
*   **Expected Response**: `201 Created` with a success message and `offer_id`.

**7. List My Forms (GET)**
*   **URL**: `http://localhost:8000/v1/my-forms/`
*   **Method**: `GET`
*   **Permissions**: Requires an authenticated user. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Expected Response**: `200 OK` with a list of form submissions for the authenticated user.

**8. Create Form Submission (POST)**
*   **URL**: `http://localhost:8000/v1/my-forms/`
*   **Method**: `POST`
*   **Permissions**: Requires an authenticated user. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Body (JSON)**:
    ```json
    {
        "form_type": "PrivacyNotice",
        "status": "pending",
        "e_signature_status": "pending",
        "data_payload": {"fullName": "Candidate Name", "consent": true}
    }
    ```
*   **Expected Response**: `201 Created` with the created form submission details.
    *(Note: `form_type` must be unique per candidate.)*

**9. Retrieve, Update, or Delete Form Submission (GET/PATCH/DELETE)**
*   **URL**: `http://localhost:8000/v1/my-forms/<form_submission_uuid>/`
*   **Method**: `GET`, `PATCH`, `DELETE`
*   **Permissions**: Requires an authenticated user who owns the form. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Body (JSON for PATCH)**:
    ```json
    {
        "status": "completed",
        "e_signature_status": "signed",
        "data_payload": {"fullName": "Candidate Name", "consent": true, "updatedField": "newValue"}
    }
    ```
*   **Expected Response**:
    *   `GET`: `200 OK` with form submission details.
    *   `PATCH`: `200 OK` with updated form submission details.
    *   `DELETE`: `204 No Content`.
    *(Note: `form_type` cannot be changed via PATCH. Completed forms cannot be deleted.)*

**10. HRSS/RC Users Report (GET)**
*   **URL**: `http://localhost:8000/v1/hr/users-report/`
*   **Method**: `GET`
*   **Permissions**: Requires an authenticated user with `is_admin=True`. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Expected Response**: `200 OK` with a list of all users, including their nested offer data and form submissions.

**11. My Post-Joining Details (GET/PATCH)**
*   **URL**: `http://localhost:8000/v1/my-post-joining-details/`
*   **Method**: `GET`, `PATCH`
*   **Permissions**: Requires an authenticated user. Include the `access` token in the `Authorization: Bearer <access_token>` header.
*   **Body (JSON for PATCH)**:
    ```json
    {
        "bank_name": "New Bank Name",
        "account_number": "1234567890",
        "benefits_enrolled": true,
        "compliance_training_completed": true,
        "it_asset_confirmed": true,
        "buddy_assigned": true
    }
    ```
*   **Expected Response**:
    *   `GET`: `200 OK` with the authenticated user's post-joining details.
    *   `PATCH`: `200 OK` with updated post-joining details.

## Templated Frontend Pages

These pages are served directly by Django and use JavaScript for dynamic interactions with the `/v1/` APIs.

**1. Homepage (GET)**
*   **URL**: `http://localhost:8000/`
*   **Description**: Publicly accessible homepage.

**2. Register Page (GET)**
*   **URL**: `http://localhost:8000/register/`
*   **Description**: Page for new users to register an account. Submits data to `/v1/register/` API.

**3. Login Page (GET)**
*   **URL**: `http://localhost:8000/login/`
*   **Description**: Page for existing users to log in. Submits credentials to `/v1/token/` API.

**4. Dashboard (GET)**
*   **URL**: `http://localhost:8000/dashboard/`
*   **Description**: Protected page for authenticated users, displaying personal information, forms list, and post-joining details. Fetches data from `/v1/my-forms/` and `/v1/my-post-joining-details/`.

**5. Form Management Page (GET)**
*   **URL**: `http://localhost:8000/forms/manage/`
*   **Description**: Protected page for authenticated users to view, create, update, and delete their form submissions. Interacts with `/v1/my-forms/` APIs.

**6. Post-Joining Details Page (GET)**
*   **URL**: `http://localhost:8000/post-joining/details/`
*   **Description**: Protected page for authenticated users to view and update their post-joining information. Interacts with `/v1/my-post-joining-details/` API.

**7. HRSS/RC Report Page (GET)**
*   **URL**: `http://localhost:8000/hr/report/`
*   **Description**: Protected page for HRSS, RC, or Admin users to view a comprehensive report of all users, their offer data, and form submissions. Interacts with `/v1/hr/users-report/` API.

## Audit Logging

Audit logs are configured to output to the console and to `apps/backend/audit.log` file (relative to the backend directory). Actions like user registration and status updates will be logged.

## Multi-Language Support

The backend includes a middleware that attempts to activate a language based on the `Accept-Language` HTTP header.

**To test:** Include the `Accept-Language` header in your API requests. For example, to request a response in Spanish (if translations were available):
*   **Header**: `Accept-Language: es`
*   **Header**: `Accept-Language: en` (for English)

Note that actual translations for response messages would need to be implemented in Django's internationalization system (e.g., using `gettext_lazy` for strings and `makemessages` to generate translation files), which is beyond the scope of this backend generation. This setup provides the foundation for the backend to recognize and attempt to set the language.

## Next Steps for User

Please follow the "Setup Instructions" above to get the backend running in your environment. Once set up, you can test the provided API endpoints.


// apps/backend/static/js/main.js
console.log("Frontend JavaScript loaded!");

// Example: Simple interaction
document.addEventListener('DOMContentLoaded', () => {
    const header = document.querySelector('header h1');
    if (header) {
        header.addEventListener('click', () => {
            alert('Header clicked!');
        });
    }
});
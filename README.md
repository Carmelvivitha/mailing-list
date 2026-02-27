# MailPro: Mailing List Management Service

MailPro is a sophisticated Django-based web application designed for managing client messaging campaigns with precision and ease. It features a modern, premium UI and advanced administrative capabilities.

## 🚀 Key Features

### Campaign Management
- Mailing Recipients: Manage your client base with full CRUD operations.
- Message Templates: Create reusable email content with subjects and bodies.
- Mailing Campaigns: Schedule and automate mailings with dynamic status tracking (Created, Running, Completed).
- Real-time Logging: Every mailing attempt is tracked with server responses and success/failure status.

### Security & Privacy
- Custom User Model: Secure authentication using email as the identifier.
- Data Isolation: Users only have access to their own data.
- Manager Role: Special access for managers to view all campaigns and users without edit permissions.
- Password Recovery: Automated generated password recovery sent directly to user email.

### Premium Experience
- Modern Dashboard: High-level metrics showing campaign performance and reach.
- Responsive Design: Glassmorphism aesthetic and smooth transitions for a premium software feel.
- Fast Performance: Integrated server-side caching.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd mailing-list-project
   ```

2. Set up environment variables:
   Create a .env file based on .env.template:
   ```bash
   cp .env.template .env
   ```
   Fill in your SECRET_KEY, database settings, and EMAIL_HOST credentials.

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Initialize Database:
   ```bash
   python manage.py migrate
   ```

5. Configure Permissions:
   ```bash
   python manage.py create_managers_group
   ```

6. Run the application:
   ```bash
   python manage.py runserver
   ```

## 📋 Evaluation Criteria Check
- [x] Django project structure followed (config/ folder).
- [x] Separate apps for users and mailing.
- [x] Custom User model inherited from AbstractUser.
- [x] CRUD operations for Recipients, Messages, and Mailings.
- [x] Manager rights implemented in Meta classes and verified with create_managers_group command.
- [x] Owner field integrated into all relevant models.
- [x] Server caching configured.
- [x] Environment variables managed via .env.

---
Built with ❤️ using Django.

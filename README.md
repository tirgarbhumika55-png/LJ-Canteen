# LJ Canteen Management System

LJ Canteen is a comprehensive web-based application designed to streamline canteen operations. Built with the Django web framework, it provides a robust system for managing user registrations, food inventory, and administrative tasks.

## 🚀 Features

- **User Authentication**: Secure registration and login/logout system for users.
- **Admin Dashboard**: A dedicated interface for administrators to manage user accounts and food items.
- **Food Inventory Management**: Add, update, and delete food items with ease.
- **Email Notifications**: Integrated SMTP system for automated email communication.
- **Data Export**: Export canteen data (like food items) to Excel for reporting and analysis.
- **Responsive Design**: Modern UI with smooth transitions and animations for a great user experience.

## 🛠️ Tech Stack

- **Backend**: [Django](https://www.djangoproject.com/) (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite (Default) / Support for MySQL
- **Environment Management**: `python-dotenv` for managing sensitive configurations.

## 📦 Installation & Setup

Follow these steps to get the project running locally:

### 1. Clone the repository
```bash
git clone https://github.com/your-username/LJ-Canteen.git
cd LJ-Canteen
```

### 2. Set up a Virtual Environment
```bash
# Create a virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
*(Note: If `requirements.txt` is missing, manual installation of `django`, `python-dotenv`, and `openpyxl` may be required.)*

### 4. Configure Environment Variables
Create a `.env` file in the root directory and add the following:
```env
SECRET_KEY=your_django_secret_key
DEBUG=True
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 5. Apply Migrations
```bash
python manage.py migrate
```

### 6. Run the Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

## 📁 Project Structure

- `Admin/`: Handles administrative functionalities and templates.
- `Login_register/`: Manages user authentication and registration.
- `Lj_canteen/`: Core project settings and configuration.
- `media/`: Directory for uploaded media files (images, etc.).
- `static/`: Contains CSS, JS, and global assets.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

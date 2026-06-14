# 👗 Stitchora — Fashion Rental & Stitching Platform

<div align="center">

![Stitchora](https://img.shields.io/badge/Stitchora-Fashion%20Platform-ff6b6b?style=for-the-badge)
![Django](https://img.shields.io/badge/Django-4.2+-092E20?style=for-the-badge&logo=django)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)
![DRF](https://img.shields.io/badge/DRF-REST%20API-red?style=for-the-badge)

**Rent premium outfits, get custom stitching, or sell your pre-owned fashion — all in one place!**

</div>

---

## 📖 About

**Stitchora** is a modern fashion platform built with **Django** and **Django REST Framework** that combines:
- 👔 **Outfit Rentals** — Rent designer wear for men, women, and couples
- ✂️ **Custom Stitching** — Get tailor-made outfits designed to your specifications
- 💰 **Sell Your Clothes** — List your pre-owned fashion items for others to rent
- 🤖 **AI Styling Assistant** — Get personalized outfit recommendations

> 🔄 **Storage**: Uses JSON files in `./data/` folder for data storage (no database required!)

---

## ✨ Features

### 🛍️ Core Features
| Feature | Description |
|---------|-------------|
| **User Authentication** | Secure register & login system |
| **Rent Outfits** | Browse and rent men's, women's & couple outfits |
| **Custom Stitching** | Request tailor-made traditional & western wear |
| **Shopping Cart** | Add items, manage quantities, and checkout |
| **Booking System** | Book rentals with date selection & delivery |
| **User Profile** | View rental history & manage sell listings |

### 🚀 Advanced Features
| Feature | Description |
|---------|-------------|
| **AI Styling** | Smart outfit recommendations based on preferences |
| **Sell Items** | List your clothes for rent and earn money |
| **REST API** | Full RESTful API with Django REST Framework |
| **JSON Storage** | Simple file-based data storage |
| **CORS Support** | Cross-Origin Resource Sharing enabled |
| **Single File** | Entire backend in one `app.py` file |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Installation

```bash
# 1. Create virtual environment (optional but recommended)
python -m venv .venv

# 2. Activate virtual environment
# On Windows PowerShell:
.venv\Scripts\Activate.ps1
# On Windows CMD:
.venv\Scripts\activate.bat

# 3. Install dependencies from requirements.txt
pip install -r requirements.txt
```

### Running the Server

```bash
# Activate virtual environment first (if using)
.venv\Scripts\Activate.ps1

# Run the application
python app.py  # For this project, all backend code is in app.py (single-file Django setup)
```

The server will start on **http://localhost:8000**

That's it! No database setup, no migrations, no complex configuration.

---

## 📁 Project Structure

```
stitchora/
├── 📄 app.py                       # Single-file Django application (ALL BACKEND CODE)
├── 📄 requirements.txt             # Python dependencies
├── 📄 README.md                    # This file
│
├── 📂 data/                        # JSON data storage
│   ├── users.json                  # User accounts
│   ├── bookings.json               # Rental bookings
│   ├── sell-items.json             # Items listed for sale
│   └── products.json               # Product catalog
│
└── 📂 public/                      # Frontend files (HTML, CSS, JS)
    ├── index.html
    ├── assets/
    │   ├── css/
    │   ├── images/
    │   └── js/
    └── pages/
        ├── auth/                   # Login & Register
        ├── categories/             # Browse by category
        ├── rentals/                # Rental pages
        ├── stitching/              # Custom stitching
        ├── services/               # AI Styling & Sell
        ├── info/                   # About, Contact
        └── user/                   # Profile, Cart, Orders
```

---

## 🔌 API Endpoints

All endpoints are prefixed with `/api/`:

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/register` | Register a new user |
| POST | `/api/login` | Login user |

### Bookings
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/book` | Create a booking |
| GET | `/api/bookings` | Get all bookings |
| GET | `/api/bookings/<email>` | Get bookings by email |

### Sell Items
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/sell` | Submit item for selling |
| GET | `/api/sell-items` | Get all sell items |
| DELETE | `/api/sell/<id>?email=<email>` | Delete sell item |
| PATCH | `/api/sell/<id>/approve` | Approve sell item (admin) |

### Products
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products` | Get products with filters |

**Query Parameters for Products:**
- `gender`: Filter by gender (men/women/couple)
- `occasion`: Filter by occasion
- `style`: Filter by style (traditional/western)
- `color`: Filter by color
- `minPrice`: Minimum price filter
- `maxPrice`: Maximum price filter

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users` | Get all users (without passwords) |

---

## 🎨 Frontend

The frontend is served as static files from the `public/` directory. All HTML, CSS, and JavaScript files work exactly as before.

- Frontend is accessible at: `http://localhost:8000/`
- Static files are served automatically by Django

---

## 💾 Data Storage

### JSON Files in `./data` Folder

All data is stored in JSON files (no database required!):

- **users.json** — User accounts and authentication
- **bookings.json** — Rental booking records
- **sell-items.json** — User-submitted items for sale/rent
- **products.json** — Catalog products

**Advantages:**
- ✅ No database setup needed
- ✅ Easy to backup (just copy the folder)
- ✅ Human-readable data format
- ✅ Simple to edit manually if needed
- ✅ Works on any system without configuration

---

## 🛠️ Technology Stack

### Backend
- **Django 4.2+** — Web framework
- **Django REST Framework** — REST API
- **SQLite** — Database
- **django-cors-headers** — CORS support

### Frontend (Unchanged)
- HTML5, CSS3, JavaScript
- Responsive design
- Client-side routing

---

## 📝 Development Notes

### Architecture

🏗️ **Single-File Design**
- All backend code in one `app.py` file (500 lines)
- No database — direct JSON file read/write
- Django settings configured inline
- All 11 API endpoints included

✅ **Simple & Clean**
- No migrations needed
- No database setup
- No complex folder structure
- Just run `python app.py` and you're live!

✅ **Same API Contract**
- All endpoints maintain the same request/response format
- Frontend requires **no changes**
- Backward compatible with existing data

---

## 🔧 Configuration

All configuration is in the top section of `app.py`:

```python
# Change server port (default: 8000)
sys.argv = ['app.py', 'runserver', '0.0.0.0:8000']

# Data files location (default: ./data/)
DATA_DIR = BASE_DIR / 'data'

# CORS settings (default: allow all)
CORS_ALLOW_ALL_ORIGINS = True
```

---

## 🆘 Troubleshooting

### Port Already in Use
Change the port in `app.py`:
```python
sys.argv = ['app.py', 'runserver', '0.0.0.0:3000']
```

### JSON File Errors
Check that `data/` folder exists with these files:
- `users.json`
- `bookings.json`
- `sell-items.json`
- `products.json`

If files are missing or corrupted, they'll be auto-created as empty arrays `[]` on first access.

### Frontend Not Loading
Make sure `public/` folder exists with `index.html` at the root.

---

<div align="center">

**Made with ❤️ using Django + Python**

Simple. Fast. No Database Required.

</div>

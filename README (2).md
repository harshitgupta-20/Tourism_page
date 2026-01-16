# Tourism App

A full-stack web application for managing tourism tours with role-based access control for Customers, Providers, and Admins.

## 📋 Overview

This Tourism Management System allows:
- **Customers** to browse and book approved tours
- **Providers** to create and manage their tour listings
- **Admins** to approve or reject tour submissions

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: SQLite with SQLAlchemy ORM
- **Authentication**: JWT tokens with bcrypt password hashing
- **CORS**: Enabled for cross-origin requests

### Frontend
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Routing**: React Router DOM v6
- **HTTP Client**: Axios
- **Styling**: Custom CSS

## 📁 Project Structure

```
Tourism_page/
├── Backend/
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # SQLAlchemy database models
│   ├── schemas.py           # Pydantic schemas for validation
│   ├── database.py          # Database configuration
│   ├── auth.py              # Authentication endpoints
│   ├── utils.py             # Utility functions (JWT tokens)
│   ├── requirements.txt     # Python dependencies
│   └── routes/
│       ├── admin.py         # Admin-specific endpoints
│       ├── bookings.py      # Booking management
│       ├── customer.py      # Customer-specific endpoints
│       ├── provider.py      # Provider-specific endpoints
│       └── tour.py          # Tour management endpoints
│
└── frontend/
    ├── src/
    │   ├── App.tsx          # Main application component
    │   ├── AuthContext.tsx  # Authentication context provider
    │   ├── api.ts           # API service layer
    │   ├── types.ts         # TypeScript type definitions
    │   ├── main.tsx         # Application entry point
    │   ├── pages/
    │   │   ├── Login.tsx
    │   │   ├── Signup.tsx
    │   │   ├── Tours.tsx
    │   │   ├── MyBookings.tsx
    │   │   ├── ProviderTours.tsx
    │   │   └── AdminTours.tsx
    │   └── styles/          # Component-specific CSS files
    ├── index.html
    ├── package.json
    ├── tsconfig.json
    └── vite.config.ts
```

## 🗄️ Database Schema

### Tables
- **customers**: Customer user accounts
- **admins**: Admin user accounts
- **providers**: Tour provider accounts
- **tours**: Tour listings with approval status
- **bookings**: Customer tour bookings

### Relationships
- Providers have many Tours
- Tours belong to one Provider
- Tours can be approved by one Admin
- Customers have many Bookings
- Tours have many Bookings

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to the Backend directory:
```bash
cd Backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the FastAPI server:
```bash
uvicorn main:app --reload
```

The backend API will be available at `http://localhost:8000`

API documentation (Swagger UI): `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173` (or the port shown in terminal)

## 🔐 Authentication & Authorization

The application uses JWT (JSON Web Tokens) for authentication with role-based access control:

- **Customer Role**: Can browse approved tours and create bookings
- **Provider Role**: Can create and manage their own tours
- **Admin Role**: Can approve or reject pending tours

### User Registration
Users must specify their role during signup (customer, provider, or admin).

## 📡 API Endpoints

### Authentication
- `POST /signup` - Register a new user
- `POST /login` - Login and receive JWT token

### Tours
- `GET /tours` - Get all approved tours
- `POST /tours` - Create a new tour (Provider only)
- `PUT /tours/{id}` - Update tour (Provider only)
- `DELETE /tours/{id}` - Delete tour (Provider only)

### Admin
- `GET /admin/tours` - Get pending tours (Admin only)
- `PUT /admin/tours/{id}/approve` - Approve tour (Admin only)
- `PUT /admin/tours/{id}/reject` - Reject tour (Admin only)

### Bookings
- `GET /bookings` - Get user bookings (Customer only)
- `POST /bookings` - Create booking (Customer only)
- `PUT /bookings/{id}` - Update booking status

## 🎨 Features

### Customer Features
- Browse approved tours
- Book tours
- View booking history
- Manage bookings (pending, confirmed, cancelled)

### Provider Features
- Create tour listings
- Edit tour details (title, description, price)
- View tour approval status
- Manage tour inventory

### Admin Features
- Review pending tour submissions
- Approve or reject tours
- Manage platform content

## 🔧 Configuration

### Backend Configuration
- Database: SQLite (`tours.db`) - configurable in `database.py`
- CORS: Currently allows all origins - modify in `main.py` for production

### Frontend Configuration
- API Base URL: Configure in `src/api.ts`
- Default port: 5173 (Vite default)

## 📦 Build for Production

### Backend
```bash
# The FastAPI app can be deployed with:
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend
```bash
npm run build
```
Build output will be in the `dist/` directory.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is available for educational and commercial use.

## 👥 Authors

Tourism App Development Team

---

## 🐛 Known Issues & Limitations

- CORS is currently set to allow all origins - should be restricted in production
- No file upload functionality for tour images
- No payment gateway integration
- No email notifications for bookings

## 🔮 Future Enhancements

- Add tour image uploads
- Implement payment processing
- Add email notifications
- Include tour ratings and reviews
- Add search and filtering capabilities
- Implement pagination for large datasets
- Add tour availability calendar
- Multi-language support

## ER Diagram

<?plantuml 1.2026.1beta2?><svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" contentStyleType="text/css" data-diagram-type="CLASS" height="572px" preserveAspectRatio="none" style="width:608px;height:572px;background:#FFFFFF;" version="1.1" viewBox="0 0 608 572" width="608px" zoomAndPan="magnify"><defs/><g><!--class Customer--><g class="entity" data-qualified-name="Customer" data-source-line="1" id="ent0002"><rect fill="#F1F1F1" height="113.1875" rx="2.5" ry="2.5" style="stroke:#181818;stroke-width:0.5;" width="207.2275" x="7" y="221.63"/><ellipse cx="72.3618" cy="237.63" fill="#ADD1B2" rx="11" ry="11" style="stroke:#181818;stroke-width:1;"/><path d="M76.4712,243.63 L68.7524,243.63 L68.7524,231.2394 L76.4712,231.2394 L76.4712,233.3956 L71.2056,233.3956 L71.2056,236.0675 L75.9712,236.0675 L75.9712,238.2238 L71.2056,238.2238 L71.2056,241.4738 L76.4712,241.4738 L76.4712,243.63 Z " fill="#000000"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="68.0039" x="92.8618" y="242.4767">Customer</text><line style="stroke:#181818;stroke-width:0.5;" x1="8" x2="213.2275" y1="253.63" y2="253.63"/><g data-visibility-modifier="IE_MANDATORY"><ellipse cx="18" cy="267.2784" fill="#000000" rx="3" ry="3" style="stroke:#000000;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="27" y="270.6251">id : Integer &#171;PK&#187;</text><line style="stroke:#181818;stroke-width:1;" x1="8" x2="213.2275" y1="277.9269" y2="277.9269"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="195.2275" x="13" y="294.922">username : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="163.5977" x="13" y="311.2189">email : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.1104" x="13" y="327.5157">password : String</text></g><!--class Admin--><g class="entity" data-qualified-name="Admin" data-source-line="9" id="ent0003"><rect fill="#F1F1F1" height="113.1875" rx="2.5" ry="2.5" style="stroke:#181818;stroke-width:0.5;" width="207.2275" x="111" y="7"/><ellipse cx="187.9316" cy="23" fill="#ADD1B2" rx="11" ry="11" style="stroke:#181818;stroke-width:1;"/><path d="M192.041,29 L184.3223,29 L184.3223,16.6094 L192.041,16.6094 L192.041,18.7656 L186.7754,18.7656 L186.7754,21.4375 L191.541,21.4375 L191.541,23.5938 L186.7754,23.5938 L186.7754,26.8438 L192.041,26.8438 L192.041,29 Z " fill="#000000"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="44.8643" x="208.4316" y="27.8467">Admin</text><line style="stroke:#181818;stroke-width:0.5;" x1="112" x2="317.2275" y1="39" y2="39"/><g data-visibility-modifier="IE_MANDATORY"><ellipse cx="122" cy="52.6484" fill="#000000" rx="3" ry="3" style="stroke:#000000;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="131" y="55.9951">id : Integer &#171;PK&#187;</text><line style="stroke:#181818;stroke-width:1;" x1="112" x2="317.2275" y1="63.2969" y2="63.2969"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="195.2275" x="117" y="80.292">username : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="163.5977" x="117" y="96.5889">email : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.1104" x="117" y="112.8857">password : String</text></g><!--class Provider--><g class="entity" data-qualified-name="Provider" data-source-line="17" id="ent0004"><rect fill="#F1F1F1" height="113.1875" rx="2.5" ry="2.5" style="stroke:#181818;stroke-width:0.5;" width="248.2158" x="353.51" y="7"/><ellipse cx="444.2707" cy="23" fill="#ADD1B2" rx="11" ry="11" style="stroke:#181818;stroke-width:1;"/><path d="M448.3801,29 L440.6614,29 L440.6614,16.6094 L448.3801,16.6094 L448.3801,18.7656 L443.1145,18.7656 L443.1145,21.4375 L447.8801,21.4375 L447.8801,23.5938 L443.1145,23.5938 L443.1145,26.8438 L448.3801,26.8438 L448.3801,29 Z " fill="#000000"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="58.1943" x="464.7707" y="27.8467">Provider</text><line style="stroke:#181818;stroke-width:0.5;" x1="354.51" x2="600.7258" y1="39" y2="39"/><g data-visibility-modifier="IE_MANDATORY"><ellipse cx="364.51" cy="52.6484" fill="#000000" rx="3" ry="3" style="stroke:#000000;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="373.51" y="55.9951">id : Integer &#171;PK&#187;</text><line style="stroke:#181818;stroke-width:1;" x1="354.51" x2="600.7258" y1="63.2969" y2="63.2969"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="236.2158" x="359.51" y="80.292">company_name : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="163.5977" x="359.51" y="96.5889">email : String &#171;unique&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.1104" x="359.51" y="112.8857">password : String</text></g><!--class Tour--><g class="entity" data-qualified-name="Tour" data-source-line="25" id="ent0005"><rect fill="#F1F1F1" height="162.0781" rx="2.5" ry="2.5" style="stroke:#181818;stroke-width:0.5;" width="193.207" x="249.01" y="197.19"/><ellipse cx="325.4905" cy="213.19" fill="#ADD1B2" rx="11" ry="11" style="stroke:#181818;stroke-width:1;"/><path d="M329.5998,219.19 L321.8811,219.19 L321.8811,206.7994 L329.5998,206.7994 L329.5998,208.9556 L324.3342,208.9556 L324.3342,211.6275 L329.0998,211.6275 L329.0998,213.7838 L324.3342,213.7838 L324.3342,217.0338 L329.5998,217.0338 L329.5998,219.19 Z " fill="#000000"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="31.7461" x="345.9905" y="218.0367">Tour</text><line style="stroke:#181818;stroke-width:0.5;" x1="250.01" x2="441.217" y1="229.19" y2="229.19"/><g data-visibility-modifier="IE_MANDATORY"><ellipse cx="260.01" cy="242.8384" fill="#000000" rx="3" ry="3" style="stroke:#000000;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="269.01" y="246.1851">id : Integer &#171;PK&#187;</text><line style="stroke:#181818;stroke-width:1;" x1="250.01" x2="441.217" y1="253.4869" y2="253.4869"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="82.7695" x="255.01" y="270.482">title : String</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.3975" x="255.01" y="286.7789">description : Text</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="83.0361" x="255.01" y="303.0757">price : Float</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="181.207" x="255.01" y="319.3726">provider_id : Integer &#171;FK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="166.4346" x="255.01" y="335.6695">admin_id : Integer &#171;FK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="98.417" x="255.01" y="351.9664">status : String</text></g><!--class Booking--><g class="entity" data-qualified-name="Booking" data-source-line="36" id="ent0006"><rect fill="#F1F1F1" height="129.4844" rx="2.5" ry="2.5" style="stroke:#181818;stroke-width:0.5;" width="200.4941" x="55.37" y="436.27"/><ellipse cx="123.121" cy="452.27" fill="#ADD1B2" rx="11" ry="11" style="stroke:#181818;stroke-width:1;"/><path d="M127.2304,458.27 L119.5116,458.27 L119.5116,445.8794 L127.2304,445.8794 L127.2304,448.0356 L121.9647,448.0356 L121.9647,450.7075 L126.7304,450.7075 L126.7304,452.8638 L121.9647,452.8638 L121.9647,456.1138 L127.2304,456.1138 L127.2304,458.27 Z " fill="#000000"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="56.4922" x="143.621" y="457.1167">Booking</text><line style="stroke:#181818;stroke-width:0.5;" x1="56.37" x2="254.8641" y1="468.27" y2="468.27"/><g data-visibility-modifier="IE_MANDATORY"><ellipse cx="66.37" cy="481.9184" fill="#000000" rx="3" ry="3" style="stroke:#000000;stroke-width:1;"/></g><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="115.958" x="75.37" y="485.2651">id : Integer &#171;PK&#187;</text><line style="stroke:#181818;stroke-width:1;" x1="56.37" x2="254.8641" y1="492.5669" y2="492.5669"/><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="188.4941" x="61.37" y="509.562">customer_id : Integer &#171;FK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="151.252" x="61.37" y="525.8589">tour_id : Integer &#171;FK&#187;</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="122.0488" x="61.37" y="542.1557">total_price : Float</text><text fill="#000000" font-family="sans-serif" font-size="14" lengthAdjust="spacing" textLength="98.417" x="61.37" y="558.4526">status : String</text></g><!--link Customer to Booking--><g class="link" data-entity-1="ent0002" data-entity-2="ent0006" data-link-type="crowfoot" data-source-line="46" id="lnk7"><path codeLine="46" d="M123.6279,343.0588 C129.8779,373.7188 132.456,386.3724 138.946,418.2224" fill="none" id="Customer-Booking" style="stroke:#181818;stroke-width:1;"/><line style="stroke:#181818;stroke-width:1;" x1="118.9096" x2="126.7484" y1="339.9384" y2="338.3404"/><line style="stroke:#181818;stroke-width:1;" x1="119.5088" x2="127.3476" y1="342.8779" y2="341.28"/><line style="stroke:#181818;stroke-width:1;" x1="123.6279" x2="122.03" y1="343.0588" y2="335.22"/><line style="stroke:#181818;stroke-width:1;" x1="140.9427" x2="148.4192" y1="428.0211" y2="434.662"/><line style="stroke:#181818;stroke-width:1;" x1="140.9427" x2="136.6608" y1="428.0211" y2="437.058"/><line style="stroke:#181818;stroke-width:1;" x1="140.9427" x2="142.54" y1="428.0211" y2="435.86"/><ellipse cx="139.7447" cy="422.1419" fill="none" rx="4" ry="4" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="48.3247" x="137.61" y="402.3369">creates</text></g><!--link Tour to Booking--><g class="link" data-entity-1="ent0005" data-entity-2="ent0006" data-link-type="crowfoot" data-source-line="47" id="lnk8"><path codeLine="47" d="M271.2622,365.6242 C249.6222,390.7742 242.9906,398.476 222.4506,422.346" fill="none" id="Tour-Booking" style="stroke:#181818;stroke-width:1;"/><line style="stroke:#181818;stroke-width:1;" x1="270.839" x2="276.9032" y1="359.9832" y2="365.201"/><line style="stroke:#181818;stroke-width:1;" x1="268.8823" x2="274.9465" y1="362.2572" y2="367.4751"/><line style="stroke:#181818;stroke-width:1;" x1="271.2622" x2="276.48" y1="365.6242" y2="359.56"/><line style="stroke:#181818;stroke-width:1;" x1="215.928" x2="215.258" y1="429.926" y2="439.9035"/><line style="stroke:#181818;stroke-width:1;" x1="215.928" x2="206.162" y1="429.926" y2="432.0765"/><line style="stroke:#181818;stroke-width:1;" x1="215.928" x2="210.71" y1="429.926" y2="435.99"/><ellipse cx="219.8416" cy="425.378" fill="none" rx="4" ry="4" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="22.9785" x="251.61" y="402.3369">has</text></g><!--link Provider to Tour--><g class="link" data-entity-1="ent0004" data-entity-2="ent0005" data-link-type="crowfoot" data-source-line="48" id="lnk9"><path codeLine="48" d="M438.7115,127.2573 C424.2015,150.6373 420.7763,156.1588 404.9463,181.6488" fill="none" id="Provider-Tour" style="stroke:#181818;stroke-width:1;"/><line style="stroke:#181818;stroke-width:1;" x1="437.4221" x2="444.2194" y1="121.7494" y2="125.9679"/><line style="stroke:#181818;stroke-width:1;" x1="435.8401" x2="442.6374" y1="124.2984" y2="128.5169"/><line style="stroke:#181818;stroke-width:1;" x1="438.7115" x2="442.93" y1="127.2573" y2="120.46"/><line style="stroke:#181818;stroke-width:1;" x1="399.6706" x2="400.5471" y1="190.1439" y2="200.1054"/><line style="stroke:#181818;stroke-width:1;" x1="399.6706" x2="390.3529" y1="190.1439" y2="193.7746"/><line style="stroke:#181818;stroke-width:1;" x1="399.6706" x2="395.45" y1="190.1439" y2="196.94"/><ellipse cx="402.836" cy="185.0468" fill="none" rx="4" ry="4" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="33.5981" x="423.61" y="163.2569">owns</text></g><!--link Admin to Tour--><g class="link" data-entity-1="ent0003" data-entity-2="ent0005" data-link-type="crowfoot" data-source-line="49" id="lnk10"><path codeLine="49" d="M253.2275,127.2704 C267.6375,150.6504 271.0102,156.1239 286.7102,181.6139" fill="none" id="Admin-Tour" style="stroke:#181818;stroke-width:1;"/><line style="stroke:#181818;stroke-width:1;" x1="247.7236" x2="254.5339" y1="125.9639" y2="121.7664"/><line style="stroke:#181818;stroke-width:1;" x1="249.2976" x2="256.108" y1="128.5178" y2="124.3203"/><line style="stroke:#181818;stroke-width:1;" x1="253.2275" x2="249.03" y1="127.2704" y2="120.46"/><line style="stroke:#181818;stroke-width:1;" x1="291.9545" x2="301.2587" y1="190.1284" y2="193.7934"/><line style="stroke:#181818;stroke-width:1;" x1="291.9545" x2="291.0413" y1="190.1284" y2="200.0866"/><line style="stroke:#181818;stroke-width:1;" x1="291.9545" x2="296.15" y1="190.1284" y2="196.94"/><ellipse cx="288.8079" cy="185.0197" fill="none" rx="4" ry="4" style="stroke:#181818;stroke-width:1;"/><text fill="#000000" font-family="sans-serif" font-size="13" lengthAdjust="spacing" textLength="60.2329" x="277.61" y="163.2569">approves</text></g><?plantuml-src nPFFQi904CRl-nIB5w6G5n0Hse9GUf7MUnYIGOScEt5tLYlQT-_aZoceARcKvh8mlu_CDz_EeXEIetsEGRX4Rq_6wlT0kPtP5oUuqTfyldfTB1gG9CqH0te79QheNJovZMgYert4JeSbK358AmZXm3xl1URB66oTFEObkV-tiVAyftnq81cN5RXZ-aTkrXp7Eb5zyMEXAUKOCa-L43i5Q_oKjg6dh5Ok2uPBfHqwlUgnlFI0-d86QH2G6ExvVsB-g4SU6MQtZ8EDHEFu1GeKwUrmTznDxHiMKESIjbG5qx-2ypb9-DJRdjb9vX44myGqLt7Bjw2iNvgEDrg5V71Asys-Gb3LeUkFlm40?></g></svg>
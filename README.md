# Corporate Wellness & Stress Assessment Portal

A modern, medical-themed web application for employee stress assessment and workplace wellness management. Built with Flask and featuring a sophisticated dark theme with glass morphism effects.

## 🏥 Medical Website Features

### Design & Theme
- **Dark Medical Theme**: Professional healthcare aesthetic with deep gradients and medical color schemes
- **Glass Morphism**: Modern glass-like effects with backdrop blur and transparency
- **Medical Icons**: FontAwesome medical icons throughout the interface
- **Responsive Design**: Mobile-friendly layout that works on all devices

### Key Components

#### 1. Health Assessment Form (`/`)
- Employee information collection
- Health metrics input (age, blood pressure, sleep hours, etc.)
- Medical-themed form labels and icons
- Real-time form validation
- Professional healthcare messaging

#### 2. Results & Analysis Page (`/results`)
- Comprehensive health assessment results
- Visual stress level indicators with medical icons
- Employee health metrics display
- **Stress Prevention Guidelines**: Six key areas of workplace wellness
  - Time Management
  - Sleep Hygiene
  - Physical Activity
  - Mindfulness & Relaxation
  - Social Support
  - Nutrition & Hydration

### Technical Features
- **Flask Backend**: Python web framework with session management
- **Machine Learning**: Pre-trained Random Forest model for stress prediction
- **Glass Effects**: CSS backdrop-filter and transparency for modern UI
- **Animations**: Floating particles, hover effects, and smooth transitions
- **Responsive Grid**: CSS Grid layouts that adapt to different screen sizes

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- joblib

### Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install flask joblib
   ```
3. Ensure the model file `random_forest_model.pkl` is in the project directory
4. Run the application:
   ```bash
   python app.py
   ```

### Usage
1. Navigate to the home page (`/`)
2. Fill out the employee health assessment form
3. Submit to receive stress level analysis
4. View comprehensive results and wellness guidelines
5. Use the back button to return to the assessment form

## 🎨 Design Elements

### Color Scheme
- **Primary**: Medical teal (#00d4aa) and blue (#0099cc)
- **Background**: Dark gradients with subtle medical accents
- **Text**: High contrast white and light gray for readability
- **Accents**: Teal highlights for medical elements

### Glass Morphism
- Semi-transparent backgrounds with backdrop blur
- Subtle borders and shadows
- Layered depth effects
- Smooth hover animations

### Medical Imagery
- Stethoscope, heartbeat, and medical icons
- Professional healthcare terminology
- Wellness-focused messaging
- Corporate wellness portal branding

## 📱 Responsive Design

The application automatically adapts to different screen sizes:
- **Desktop**: Full two-column layouts with detailed information
- **Tablet**: Optimized spacing and sizing
- **Mobile**: Single-column layouts with touch-friendly controls

## 🔧 Customization

### Adding New Health Metrics
1. Update the form in `stress_predict.html`
2. Modify the Flask route in `app.py`
3. Update the results display in `results.html`

### Changing the Medical Theme
- Modify CSS variables in the style sections
- Update color schemes and gradients
- Replace medical icons with FontAwesome alternatives

### Adding New Wellness Guidelines
- Extend the precautions grid in `results.html`
- Add new precaution cards with relevant icons
- Update the CSS grid layout as needed

## 🏆 Features Summary

✅ **Medical Website Aesthetic** - Professional healthcare design  
✅ **Dark Theme with Glass Effects** - Modern, sophisticated UI  
✅ **Stress Assessment Form** - Comprehensive health data collection  
✅ **Results Analysis** - Detailed stress level evaluation  
✅ **Wellness Guidelines** - Six key areas of stress prevention  
✅ **Responsive Design** - Works on all devices  
✅ **Medical Icons & Terminology** - Authentic healthcare feel  
✅ **Smooth Animations** - Engaging user experience  
✅ **Session Management** - Secure data handling  

## 📄 License

This project is designed for corporate wellness and healthcare applications. Please ensure compliance with relevant healthcare data protection regulations when deploying in production environments.

---

*Built with ❤️ for workplace wellness and employee health management*




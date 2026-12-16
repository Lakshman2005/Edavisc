# Edasvic - Efficient Dynamic Storage Verification

A comprehensive final year project demonstrating the **Edasvic** (Efficient and Dynamic Storage Verification for Clouds of Industrial Internet Platforms) cryptographic scheme through an interactive web application.

## 🎯 Project Overview

This project implements a sophisticated data integrity verification system designed for cloud storage environments, particularly suited for Industrial Internet Platforms (IIP). The system uses advanced cryptographic techniques including polynomial commitments and bilinear map accumulators to ensure data integrity while minimizing computational overhead.

## 🚀 Features

### Core Functionality
- **Polynomial Commitment**: Efficient homomorphic authenticators for data chunks
- **Bilinear Map Accumulator**: Single-value accumulation of all authenticators
- **Dynamic Updates**: Support for data modification, insertion, and deletion
- **Challenge-Response Protocol**: Secure verification without data retrieval

### Interactive Demo
- Real-time performance metrics
- Configurable parameters (data size, challenge size, blocks per chunk)
- Visual verification process with detailed logging
- Performance comparison with traditional methods

### Technical Highlights
- **74% Performance Improvement** over existing schemes
- **Cryptographic Security** based on t-SDH assumption
- **High Verification Probability** (99.99% with optimal parameters)
- **Minimal Memory Overhead** for resource-constrained environments

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Cryptography**: Custom implementation of polynomial commitments and bilinear accumulators
- **UI/UX**: Modern responsive design with CSS Grid and Flexbox
- **Animations**: CSS animations and JavaScript interactions
- **Performance**: Web Crypto API integration for secure random number generation

## 📁 Project Structure

```
Edavisc/
├── index.html              # Main HTML file
├── styles.css              # CSS styles and animations
├── script.js               # Main JavaScript application
├── edasvic-core.js         # Core cryptographic implementation
├── README.md               # Project documentation
└── package.json            # Project dependencies (if needed)
```

## 🚀 Getting Started

### Prerequisites
- Modern web browser (Chrome, Firefox, Safari, Edge)
- No additional dependencies required

### Installation
1. Clone or download the project files
2. Open `index.html` in a web browser
3. Navigate through the sections to explore the project

### 🖥️ How to Run Locally

Run a simple local server to avoid browser CORS/file permission issues and ensure all assets load correctly.

#### Option A: Python (recommended; Python 3+)
```bash
python -m http.server 8000
```
Then open `http://localhost:8000` in your browser.

#### Option B: Node.js (using provided scripts)
```bash
# install dev server tools (first time only)
npm install

# start with Python-based server
npm run start

# or use http-server
npm run serve

# or use live-server (auto-reload)
npm run dev
```
Then open `http://localhost:8000` (the scripts auto-open in most setups).

#### Option C: Windows PowerShell quick start
```powershell
Start-Process powershell -ArgumentList "-NoExit","-Command","python -m http.server 8000"
```
Open `http://localhost:8000` in your browser.

### Usage
1. **Home**: Overview of the Edasvic scheme
2. **About**: Technical details and algorithm explanation
3. **Demo**: Interactive demonstration with configurable parameters
4. **Contact**: Project information and contact form

## 🔬 Algorithm Implementation

### Key Components

#### 1. Key Generation (`keyGen`)
```javascript
// Generates secret keys and public parameters
const keys = edasvic.keyGen(securityParam);
```

#### 2. Data Storage (`store`)
```javascript
// Creates polynomial commitments and authenticators
const storeResult = edasvic.store(dataChunks);
```

#### 3. Challenge Generation (`challenge`)
```javascript
// Generates random challenge for verification
const challenge = edasvic.challenge(numChunks, challengeSize);
```

#### 4. Proof Generation (`proofGen`)
```javascript
// Generates cryptographic proofs for challenged data
const proofs = edasvic.proofGen(challengeSet, mu);
```

#### 5. Proof Verification (`proofVeri`)
```javascript
// Verifies data integrity using generated proofs
const result = edasvic.proofVeri(challengeSet, mu, proofs);
```

## 📊 Performance Metrics

The demo provides real-time performance analysis including:

- **Store Time**: Time to process and store data chunks
- **Verification Time**: Time to verify data integrity
- **Memory Usage**: Estimated memory consumption
- **Verification Probability**: Likelihood of detecting data corruption

## 🔒 Security Features

- **Cryptographic Security**: Based on t-SDH assumption and random oracle model
- **Data Integrity**: Ensures stored data remains uncorrupted
- **Privacy Preservation**: Verification without revealing actual data content
- **Dynamic Support**: Secure handling of data updates

## 🎨 UI/UX Features

- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Interactive Demo**: Real-time parameter adjustment and result visualization
- **Visual Feedback**: Status indicators and progress tracking
- **Modern Aesthetics**: Clean, professional design with smooth animations

## 📈 Performance Comparison

The system demonstrates significant improvements over traditional storage verification methods:

- **Computational Efficiency**: 74% faster than existing schemes
- **Memory Usage**: Optimized for resource-constrained environments
- **Scalability**: Handles large datasets efficiently
- **Verification Accuracy**: 99.99% detection rate with optimal parameters

## 🔧 Customization

### Adjustable Parameters
- **Data Size**: Number of data chunks (10-1000)
- **Challenge Size**: Number of chunks to verify (5-50)
- **Blocks per Chunk**: Data blocks per chunk (10-100)

### Configuration Options
- Security parameter adjustment
- Cryptographic group selection
- Performance optimization settings

## 📚 Research Background

This project implements and demonstrates the cryptographic scheme proposed in the following research paper:

**H. Yu et al., "Edasvic: Enabling Efficient and Dynamic Storage Verification for Clouds of IIP," IEEE Transactions on Information Forensics and Security, vol. 19, 2024.**

### Base Paper Reference
This implementation is based on the Edasvic scheme proposed by Yu et al. All algorithmic concepts, cryptographic primitives, and verification protocols are derived from the original research paper. This project serves as an educational demonstration and practical implementation of the scheme.

### Key Contributions of the Base Paper
- Novel integration of polynomial commitments with bilinear accumulators
- Efficient authenticator accumulation for large-scale data
- Dynamic data update support with maintained security
- Comprehensive performance evaluation and comparison

### Implementation Note
This is a demonstration implementation of the Edasvic scheme for educational purposes. The implementation includes:
- Core cryptographic functions (polynomial commitments, accumulators)
- Interactive web-based demonstration
- Performance analysis and visualization
- Educational documentation and examples

## 🎓 Educational Value

This project demonstrates:
- Advanced cryptographic concepts and implementations
- Modern web development techniques
- Performance optimization strategies
- User interface design principles
- Research paper implementation and validation

## 🚀 Future Enhancements

Potential improvements and extensions:
- Integration with real cloud storage APIs
- Blockchain integration for decentralized verification
- Machine learning-based anomaly detection
- Mobile application development
- Real-time monitoring dashboard

## 📞 Contact

For questions, suggestions, or collaboration opportunities:
- **Project Type**: Final Year Project
- **Field**: Computer Science & Engineering
- **Focus**: Cryptographic Data Integrity Verification

## 📄 License

This project is created for educational purposes as part of a final year project. The cryptographic algorithms are based on published research and implemented for demonstration purposes.

---

**Note**: This is a demonstration implementation of the Edasvic scheme. For production use, additional security considerations and optimizations would be required.

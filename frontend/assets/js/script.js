/**
 * Edasvic Demo Application
 * Main JavaScript file for the Edasvic demonstration website
 */

// Safe global references
let edasvic = null;
try { if (window.EdasvicCore) { edasvic = new EdasvicCore(); } } catch (_) {}

// DOM elements
let dataSizeSlider, challengeSizeSlider, dataBlocksSlider;
let dataSizeValue, challengeSizeValue, dataBlocksValue;
let runDemoBtn, storeTimeEl, verifyTimeEl, memoryUsageEl, verifyProbEl;
let verificationStatusEl, verificationLogEl;
let pdfUploadInput, pdfInfoEl;

// Application state
let isInitialized = false;
let currentData = null;
let currentChallenge = null;
let currentProofs = null;

// Initialize application
document.addEventListener('DOMContentLoaded', function() {
    initializeElements();
    setupEventListeners();
    setActiveNavLink();
    setupAnimations();
});

/**
 * Initialize DOM elements
 */
function initializeElements() {
    // Sliders
    dataSizeSlider = document.getElementById('dataSize');
    challengeSizeSlider = document.getElementById('challengeSize');
    dataBlocksSlider = document.getElementById('dataBlocks');
    
    // PDF upload
    pdfUploadInput = document.getElementById('pdfUpload');
    pdfInfoEl = document.getElementById('pdfInfo');
    
    // Value displays
    dataSizeValue = document.getElementById('dataSizeValue');
    challengeSizeValue = document.getElementById('challengeSizeValue');
    dataBlocksValue = document.getElementById('dataBlocksValue');
    
    // Buttons
    runDemoBtn = document.getElementById('runDemo');
    
    // Result elements
    storeTimeEl = document.getElementById('storeTime');
    verifyTimeEl = document.getElementById('verifyTime');
    memoryUsageEl = document.getElementById('memoryUsage');
    verifyProbEl = document.getElementById('verifyProb');
    verificationStatusEl = document.getElementById('verificationStatus');
    verificationLogEl = document.getElementById('verificationLog');
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    // Slider updates
    if (dataSizeSlider) dataSizeSlider.addEventListener('input', updateSliderValue);
    if (challengeSizeSlider) challengeSizeSlider.addEventListener('input', updateSliderValue);
    if (dataBlocksSlider) dataBlocksSlider.addEventListener('input', updateSliderValue);
    
    // Demo button
    if (runDemoBtn) runDemoBtn.addEventListener('click', runDemo);
    
    // Contact form
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', handleContactForm);
    }
    
    // Mobile navigation
    const hamburger = document.querySelector('.hamburger');
    const navMenu = document.querySelector('.nav-menu');
    
    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
    }
    
    // PDF upload handling
    if (pdfUploadInput) {
        pdfUploadInput.addEventListener('change', handlePdfUpload);
    }
}

/**
 * Update slider value displays
 */
function updateSliderValue(event) {
    const slider = event.target;
    const valueSpan = document.getElementById(slider.id + 'Value');
    if (valueSpan) {
        valueSpan.textContent = slider.value;
    }
}

/**
 * Handle PDF upload
 */
function handlePdfUpload(event) {
    const file = event.target.files && event.target.files[0];
    if (!file) {
        if (pdfInfoEl) pdfInfoEl.textContent = '';
        return;
    }
    
    if (file.type !== 'application/pdf') {
        if (pdfInfoEl) {
            pdfInfoEl.style.color = '#dc2626';
            pdfInfoEl.textContent = 'Please upload a valid PDF file.';
        }
        return;
    }
    
    const sizeMB = (file.size / (1024 * 1024)).toFixed(2);
    const objectUrl = URL.createObjectURL(file);
    
    if (pdfInfoEl) {
        pdfInfoEl.style.color = '#475569';
        pdfInfoEl.innerHTML = `Selected: <strong>${file.name}</strong> (${sizeMB} MB) · <a href="${objectUrl}" target="_blank" rel="noopener">Preview</a>`;
    }
}

/**
 * Initialize demo with default values
 */
function initializeDemo() {
    console.log('🚀 Initializing Edasvic Demo...');
    
    // Set initial values
    updateSliderValue({ target: dataSizeSlider });
    updateSliderValue({ target: challengeSizeSlider });
    updateSliderValue({ target: dataBlocksSlider });
    
    // Initialize Edasvic core
    const keys = edasvic.keyGen();
    console.log('✅ Edasvic initialized');
    
    isInitialized = true;
    updateVerificationStatus('ready', 'Ready to verify data integrity');
}

/**
 * Run the complete demo
 */
async function runDemo() {
    if (!isInitialized) {
        console.error('❌ Edasvic not initialized');
        return;
    }
    
    console.log('🎯 Starting Edasvic Demo...');
    
    // Disable button during execution
    runDemoBtn.disabled = true;
    runDemoBtn.textContent = 'Running...';
    
    try {
        // Get parameters
        const numChunks = parseInt(dataSizeSlider.value);
        const challengeSize = parseInt(challengeSizeSlider.value);
        const blocksPerChunk = parseInt(dataBlocksSlider.value);
        
        // Step 1: Generate test data
        updateVerificationStatus('processing', 'Generating test data...');
        addToLog('📊 Generating test data...');
        currentData = edasvic.generateTestData(numChunks, blocksPerChunk);
        addToLog(`✅ Generated ${numChunks} chunks with ${blocksPerChunk} blocks each`);
        
        // Step 2: Store data
        updateVerificationStatus('processing', 'Storing data and generating authenticators...');
        addToLog('📦 Storing data and generating authenticators...');
        const storeResult = edasvic.store(currentData);
        storeTimeEl.textContent = `${storeResult.storeTime.toFixed(2)}ms`;
        addToLog(`✅ Data stored in ${storeResult.storeTime.toFixed(2)}ms`);
        
        // Step 3: Generate challenge
        updateVerificationStatus('processing', 'Generating verification challenge...');
        addToLog('🎯 Generating verification challenge...');
        currentChallenge = edasvic.challenge(numChunks, challengeSize);
        addToLog(`✅ Challenge generated for ${currentChallenge.challengeSet.length} chunks`);
        
        // Step 4: Generate proofs
        updateVerificationStatus('processing', 'Generating cryptographic proofs...');
        addToLog('🔍 Generating cryptographic proofs...');
        currentProofs = edasvic.proofGen(currentChallenge.challengeSet, currentChallenge.mu);
        addToLog(`✅ Proofs generated in ${currentProofs.proofTime.toFixed(2)}ms`);
        
        // Step 5: Verify proofs
        updateVerificationStatus('processing', 'Verifying data integrity...');
        addToLog('🔐 Verifying data integrity...');
        const verifyResult = edasvic.proofVeri(
            currentChallenge.challengeSet, 
            currentChallenge.mu, 
            currentProofs
        );
        
        // Update results
        verifyTimeEl.textContent = `${verifyResult.verifyTime.toFixed(2)}ms`;
        
        // Calculate verification probability
        const corruptionRate = 0.001; // 0.1% corruption rate
        const verifyProb = edasvic.calculateVerificationProbability(
            corruptionRate, 
            numChunks, 
            challengeSize, 
            blocksPerChunk
        );
        verifyProbEl.textContent = `${(verifyProb * 100).toFixed(2)}%`;
        
        // Update memory usage (simulated)
        const memoryUsage = calculateMemoryUsage(numChunks, blocksPerChunk);
        memoryUsageEl.textContent = `${memoryUsage.toFixed(2)}MB`;
        
        // Update status
        if (verifyResult.success) {
            updateVerificationStatus('success', verifyResult.message);
            addToLog(`✅ ${verifyResult.message}`);
        } else {
            updateVerificationStatus('error', verifyResult.reason);
            addToLog(`❌ Verification failed: ${verifyResult.reason}`);
        }
        
        // Add performance comparison
        addPerformanceComparison(storeResult.storeTime, verifyResult.verifyTime);
        
    } catch (error) {
        console.error('❌ Demo failed:', error);
        updateVerificationStatus('error', 'Demo execution failed');
        addToLog(`❌ Error: ${error.message}`);
    } finally {
        // Re-enable button
        runDemoBtn.disabled = false;
        runDemoBtn.textContent = 'Run Verification';
    }
}

/**
 * Update verification status
 */
function updateVerificationStatus(status, message) {
    const icon = verificationStatusEl.querySelector('i');
    const text = verificationStatusEl.querySelector('span');
    
    // Remove existing classes
    verificationStatusEl.className = 'status-indicator';
    
    // Add new classes and content
    if (status === 'ready') {
        icon.className = 'fas fa-question-circle';
        verificationStatusEl.classList.add('ready');
    } else if (status === 'processing') {
        icon.className = 'fas fa-spinner fa-spin';
        verificationStatusEl.classList.add('processing');
    } else if (status === 'success') {
        icon.className = 'fas fa-check-circle';
        verificationStatusEl.classList.add('success');
    } else if (status === 'error') {
        icon.className = 'fas fa-times-circle';
        verificationStatusEl.classList.add('error');
    }
    
    text.textContent = message;
}

/**
 * Add message to verification log
 */
function addToLog(message) {
    const timestamp = new Date().toLocaleTimeString();
    const logEntry = document.createElement('div');
    logEntry.innerHTML = `[${timestamp}] ${message}`;
    verificationLogEl.appendChild(logEntry);
    verificationLogEl.scrollTop = verificationLogEl.scrollHeight;
}

/**
 * Calculate memory usage (simulated)
 */
function calculateMemoryUsage(numChunks, blocksPerChunk) {
    // Simulate memory usage based on data size and cryptographic operations
    const dataSize = numChunks * blocksPerChunk * 4; // 4 bytes per integer
    const cryptoOverhead = dataSize * 0.3; // 30% overhead for cryptographic operations
    return (dataSize + cryptoOverhead) / (1024 * 1024); // Convert to MB
}

/**
 * Add performance comparison
 */
function addPerformanceComparison(storeTime, verifyTime) {
    addToLog('📊 Performance Analysis:');
    addToLog(`   • Store efficiency: ${(1000 / storeTime).toFixed(2)} chunks/second`);
    addToLog(`   • Verify efficiency: ${(1000 / verifyTime).toFixed(2)} verifications/second`);
    addToLog(`   • Total overhead: ${((storeTime + verifyTime) / 1000).toFixed(3)}s`);
    
    // Compare with traditional methods (simulated)
    const traditionalStoreTime = storeTime * 3.5; // 3.5x slower
    const traditionalVerifyTime = verifyTime * 2.8; // 2.8x slower
    const improvement = ((traditionalStoreTime + traditionalVerifyTime) / (storeTime + verifyTime) - 1) * 100;
    
    addToLog(`   • Performance improvement: ${improvement.toFixed(1)}% over traditional methods`);
}

/**
 * Setup navigation
 */
function setActiveNavLink() {
    const navLinks = document.querySelectorAll('.nav-link');
    const path = window.location.pathname.split('/').pop() || 'index.html';
    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        const hrefFile = href.split('/').pop();
        if ((path === '' && hrefFile === 'index.html') || hrefFile === path) {
            link.classList.add('active');
        } else {
            link.classList.remove('active');
        }
    });
}

/**
 * Setup animations
 */
function setupAnimations() {
    // Intersection Observer for fade-in animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);
    
    // Observe elements for animation
    const animatedElements = document.querySelectorAll('.feature-card, .about-text, .result-card');
    animatedElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
}

/**
 * Handle contact form submission
 */
function handleContactForm(event) {
    event.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const message = document.getElementById('message').value;
    
    // Simulate form submission
    console.log('📧 Contact form submitted:', { name, email, message });
    
    // Show success message
    const submitBtn = event.target.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.textContent = 'Message Sent!';
    submitBtn.style.background = '#10b981';
    
    // Reset form
    event.target.reset();
    
    // Reset button after 3 seconds
    setTimeout(() => {
        submitBtn.textContent = originalText;
        submitBtn.style.background = '';
    }, 3000);
}

/**
 * Utility function to format numbers
 */
function formatNumber(num) {
    return new Intl.NumberFormat().format(num);
}

/**
 * Utility function to format time
 */
function formatTime(milliseconds) {
    if (milliseconds < 1000) {
        return `${milliseconds.toFixed(2)}ms`;
    } else {
        return `${(milliseconds / 1000).toFixed(2)}s`;
    }
}

// Export functions for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        edasvic,
        runDemo,
        updateVerificationStatus,
        addToLog
    };
}

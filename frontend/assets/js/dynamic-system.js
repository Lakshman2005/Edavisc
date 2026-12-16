/**
 * Edasvic Dynamic Data Management System
 * Production-ready data integrity verification platform
 */

class DynamicDataManager {
    constructor() {
        this.files = new Map();
        this.verificationHistory = [];
        this.activityEntries = [];
        this.systemStats = {
            totalFiles: 0,
            verifiedFiles: 0,
            corruptedFiles: 0,
            totalDataSize: 0,
            avgVerifyTime: 0,
            successRate: 100
        };
        this.isInitialized = false;
    }

    /**
     * Initialize the dynamic system
     */
    async initialize() {
        console.log('🚀 Initializing Dynamic Data Management System...');
        
        // Initialize Edasvic core
        this.edasvic = new EdasvicCore();
        await this.edasvic.keyGen();
        
        // Load saved data from localStorage
        this.loadFromStorage();
        
        // Initialize UI
        this.initializeUI();
        
        this.isInitialized = true;
        this.addActivity('System initialized and ready', 'system');
        console.log('✅ Dynamic system initialized');
    }

    /**
     * Initialize UI components
     */
    initializeUI() {
        this.initializeFileUpload();
        this.initializeUploadButtons();
        this.initializeDashboard();
        this.updateDashboard();
        // If we're on the Upload page, render any existing files from storage
        this.renderFilesList();
    }

    /**
     * Initialize file upload functionality
     */
    initializeFileUpload() {
        const uploadZone = document.getElementById('uploadZone');
        const fileInput = document.getElementById('fileInput');
        
        if (!uploadZone || !fileInput) return;

        // Click to upload
        uploadZone.addEventListener('click', () => fileInput.click());
        
        // File input change
        fileInput.addEventListener('change', (e) => this.handleFileUpload(e.target.files));
        
        // Drag and drop
        uploadZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadZone.classList.add('dragover');
        });
        
        uploadZone.addEventListener('dragleave', () => {
            uploadZone.classList.remove('dragover');
        });
        
        uploadZone.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadZone.classList.remove('dragover');
            this.handleFileUpload(e.dataTransfer.files);
        });
    }

    /**
     * Initialize explicit buttons for select/verify
     */
    initializeUploadButtons() {
        const fileInput = document.getElementById('fileInput');
        const btnSelect = document.getElementById('btnSelectFiles');
        const btnVerifyAll = document.getElementById('btnVerifyAll');
        
        if (btnSelect && fileInput) {
            btnSelect.addEventListener('click', () => fileInput.click());
        }
        if (btnVerifyAll) {
            btnVerifyAll.addEventListener('click', () => this.verifyAll());
        }
    }

    /**
     * Handle file upload
     */
    async handleFileUpload(fileList) {
        if (!fileList || fileList.length === 0) {
            this.addActivity('No files selected', 'system');
            return;
        }
        this.addActivity(`Selected ${fileList.length} file(s)`, 'upload');
        for (const file of fileList) {
            await this.processFile(file);
        }
    }

    /**
     * Process individual file
     */
    async processFile(file) {
        const fileId = this.generateFileId();
        const fileData = {
            id: fileId,
            name: file.name,
            size: file.size,
            type: file.type,
            uploadTime: new Date(),
            status: 'uploading',
            chunks: [],
            authenticators: [],
            verificationResult: null
        };

        this.files.set(fileId, fileData);
        this.addFileToUI(fileData);
        this.addActivity(`Uploading ${file.name}`, 'upload');

        try {
            // Read file content
            const content = await this.readFileContent(file);
            
            // Chunk the data
            const chunks = this.chunkData(content, this.getChunkSize());
            fileData.chunks = chunks;
            
            // Generate authenticators (handle large/binary files gracefully)
            let verificationLevel = this.getVerificationLevel();
            const name = (file.name || '').toLowerCase();
            if (name.endsWith('.pdf')) {
                // Keep PDFs lighter to avoid memory spikes
                verificationLevel = { chunks: Math.min(verificationLevel.chunks, 30), blocks: Math.min(verificationLevel.blocks, 32) };
            }
            const authenticators = await this.generateAuthenticators(chunks, verificationLevel);
            fileData.authenticators = authenticators;
            
            // Auto-verify if enabled
            if (document.getElementById('autoVerify')?.checked) {
                await this.verifyFile(fileId);
            } else {
                fileData.status = 'ready';
            }
            
            this.updateFileUI(fileId);
            this.updateSystemStats();
            this.updateDashboard();
            this.saveToStorage();
            
            this.addActivity(`Processed ${file.name}`, 'success');
            
        } catch (error) {
            console.error('Error processing file:', error);
            fileData.status = 'error';
            fileData.error = error.message;
            this.updateFileUI(fileId);
            this.addActivity(`Error processing ${file.name}: ${error.message}`, 'error');
        }
    }

    /**
     * Read file content based on type
     */
    async readFileContent(file) {
        return new Promise((resolve, reject) => {
            const reader = new FileReader();
            const name = (file.name || '').toLowerCase();
            const ext = name.substring(name.lastIndexOf('.') + 1);

            reader.onload = (e) => {
                let content = e.target.result;

                // If ArrayBuffer, convert to string for non-PDF types
                if (content instanceof ArrayBuffer && ext !== 'pdf') {
                    try {
                        content = new TextDecoder().decode(new Uint8Array(content));
                    } catch (_) {
                        // fallback: base64
                        const bytes = new Uint8Array(content);
                        let binary = '';
                        for (let i = 0; i < bytes.length; i++) binary += String.fromCharCode(bytes[i]);
                        content = btoa(binary);
                    }
                }

                try {
                    // Prefer extension-based parsing for better compatibility
                    if (ext === 'json' || file.type === 'application/json') {
                        resolve(JSON.parse(typeof content === 'string' ? content : '')); 
                    } else if (ext === 'csv' || file.type === 'text/csv' || file.type === 'application/vnd.ms-excel') {
                        resolve(this.parseCSV(typeof content === 'string' ? content : ''));
                    } else if (ext === 'txt' || file.type === 'text/plain') {
                        resolve((typeof content === 'string' ? content : '').split('\n'));
                    } else if (ext === 'pdf' || file.type === 'application/pdf') {
                        // Keep raw bytes for binary-safe processing (works for strict mode)
                        const buf = e.target.result;
                        resolve(new Uint8Array(buf));
                    } else {
                        // default: treat as text
                        resolve(typeof content === 'string' ? content : '');
                    }
                } catch (err) {
                    reject(new Error('Failed to parse file content'));
                }
            };

            reader.onerror = () => reject(new Error('Failed to read file'));

            // Choose best reader based on extension
            if (ext === 'json' || ext === 'csv' || ext === 'txt' || file.type.startsWith('text/')) {
                reader.readAsText(file);
            } else {
                reader.readAsArrayBuffer(file);
            }
        });
    }

    /**
     * Parse CSV content
     */
    parseCSV(content) {
        const lines = content.split('\n');
        const result = [];
        
        for (const line of lines) {
            if (line.trim()) {
                result.push(line.split(',').map(cell => cell.trim()));
            }
        }
        
        return result;
    }

    /**
     * Chunk data based on size setting
     */
    chunkData(data, chunkSize) {
        const chunks = [];
        const chunkSizeBytes = this.getChunkSizeBytes(chunkSize);

        // Binary-safe chunking
        if (data instanceof Uint8Array) {
            for (let i = 0; i < data.length; i += chunkSizeBytes) {
                chunks.push(data.subarray(i, i + chunkSizeBytes));
            }
            return chunks.length ? chunks : [new Uint8Array(0)];
        }
        let dataString = '';
        if (typeof data === 'string') {
            dataString = data;
        } else if (data instanceof ArrayBuffer) {
            dataString = new TextDecoder().decode(new Uint8Array(data));
        } else {
            try { dataString = JSON.stringify(data); } catch (_) { dataString = String(data); }
        }
        for (let i = 0; i < dataString.length; i += chunkSizeBytes) {
            chunks.push(dataString.slice(i, i + chunkSizeBytes));
        }
        return chunks.length ? chunks : [''];
    }

    /**
     * Get chunk size in bytes
     */
    getChunkSizeBytes(size) {
        const sizes = {
            small: 1024,    // 1KB
            medium: 10240,  // 10KB
            large: 102400   // 100KB
        };
        return sizes[size] || sizes.medium;
    }

    /**
     * Get verification level
     */
    getVerificationLevel() {
        const level = document.getElementById('verificationLevel')?.value || 'standard';
        const levels = {
            standard: { chunks: 10, blocks: 20 },
            thorough: { chunks: 50, blocks: 30 },
            maximum: { chunks: 100, blocks: 50 }
        };
        return levels[level] || levels.standard;
    }

    /**
     * Get chunk size setting
     */
    getChunkSize() {
        return document.getElementById('chunkSize')?.value || 'medium';
    }

    /**
     * Generate authenticators for file chunks
     */
    async generateAuthenticators(chunks, verificationLevel) {
        const startTime = performance.now();
        
        // Convert chunks to numeric data for Edasvic
        const numericChunks = chunks.map(chunk => {
            if (chunk instanceof Uint8Array) {
                return Array.from(chunk.slice(0, verificationLevel.blocks));
            }
            const bytes = new TextEncoder().encode(String(chunk));
            return Array.from(bytes).slice(0, verificationLevel.blocks);
        });
        
        // Store in Edasvic and get authenticators
        const storeResult = this.edasvic.store(numericChunks);
        
        const endTime = performance.now();
        const processingTime = endTime - startTime;
        
        // Avoid keeping BigInt-heavy data structures in state/storage
        return {
            authCount: storeResult.authenticators?.length || 0,
            accumulator: storeResult.accumulator ? storeResult.accumulator.toString() : null,
            processingTime: processingTime
        };
    }

    /**
     * Verify file integrity
     */
    async verifyFile(fileId) {
        const fileData = this.files.get(fileId);
        if (!fileData) return;

        fileData.status = 'verifying';
        this.updateFileUI(fileId);
        this.addActivity(`Verifying ${fileData.name}`, 'verify');

        try {
            if (!fileData.chunks || fileData.chunks.length === 0) {
                const ok = await this.rehydrateChunks(fileData);
                if (!ok) {
                    fileData.status = 'ready';
                    this.updateFileUI(fileId);
                    this.addActivity(`Cannot verify ${fileData.name}: original bytes required (hash mismatch)`, 'error');
                    return;
                }
            }
            const startTime = performance.now();
            
            // Generate challenge
            const challengeSize = Math.min(10, fileData.chunks.length);
            const challenge = this.edasvic.challenge(fileData.chunks.length, challengeSize);
            
            // Generate proofs
            const proofs = this.edasvic.proofGen(challenge.challengeSet, challenge.mu);
            
            // Verify proofs
            const strict = false;
            const verifyResult = this.edasvic.proofVeri(
                challenge.challengeSet, 
                challenge.mu, 
                proofs,
                { strict }
            );
            
            const endTime = performance.now();
            const verifyTime = endTime - startTime;
            
            fileData.verificationResult = {
                success: verifyResult.success,
                verifyTime: verifyTime,
                timestamp: new Date(),
                challengeSize: challengeSize
            };
            
            fileData.status = verifyResult.success ? 'verified' : 'corrupted';
            
            // Update verification history
            this.verificationHistory.push({
                fileId: fileId,
                fileName: fileData.name,
                success: verifyResult.success,
                verifyTime: verifyTime,
                timestamp: new Date()
            });
            
            this.updateFileUI(fileId);
            this.updateSystemStats();
            this.updateDashboard();
            this.saveToStorage();
            
            const status = verifyResult.success ? 'verified' : 'corrupted';
            this.addActivity(`${fileData.name} ${status}`, status);
            
        } catch (error) {
            console.error('Verification error:', error);
            fileData.status = 'error';
            fileData.error = error.message;
            this.updateFileUI(fileId);
            this.addActivity(`Verification failed for ${fileData.name}`, 'error');
        }
    }

    /**
     * Verify all files that are ready or previously verified/corrupted
     */
    async verifyAll() {
        if (this.files.size === 0) {
            this.addActivity('No files to verify', 'system');
            return;
        }
        this.addActivity('Starting verification for all files', 'verify');
        for (const [fileId, fileData] of this.files.entries()) {
            if (fileData.status !== 'uploading' && fileData.status !== 'verifying') {
                await this.verifyFile(fileId);
            }
        }
        this.updateSystemStats();
        this.updateDashboard();
        this.addActivity('Completed verification for all files', 'success');
    }

    /**
     * Add file to UI
     */
    addFileToUI(fileData) {
        const fileList = document.getElementById('fileList');
        if (!fileList) return;

        // Remove "no files" message
        const noFiles = fileList.querySelector('.no-files');
        if (noFiles) noFiles.remove();

        const fileItem = document.createElement('div');
        fileItem.className = 'file-item';
        fileItem.id = `file-${fileData.id}`;
        
        fileItem.innerHTML = `
            <div class="file-icon">
                <i class="fas fa-file"></i>
            </div>
            <div class="file-info">
                <div class="file-name">${fileData.name}</div>
                <div class="file-size">${this.formatFileSize(fileData.size)}</div>
            </div>
            <div class="file-status ${fileData.status}">${fileData.status}</div>
            <div class="file-actions">
                <button class="file-action-btn verify" onclick="dynamicSystem.verifyFile('${fileData.id}')">
                    Verify
                </button>
                <button class="file-action-btn delete" onclick="dynamicSystem.deleteFile('${fileData.id}')">
                    Delete
                </button>
            </div>
        `;
        
        fileList.appendChild(fileItem);
    }

    /**
     * Render all files from current state (used on page load/navigation)
     */
    renderFilesList() {
        const fileList = document.getElementById('fileList');
        if (!fileList) return; // Not on upload page

        // Reset list
        fileList.innerHTML = '';

        if (!this.files || this.files.size === 0) {
            fileList.innerHTML = '<div class="no-files">No files uploaded yet</div>';
            return;
        }

        for (const [, fileData] of this.files.entries()) {
            this.addFileToUI(fileData);
            // Ensure latest status tooltip for error
            const item = document.getElementById(`file-${fileData.id}`);
            if (item) {
                const statusEl = item.querySelector('.file-status');
                if (statusEl) {
                    if (fileData.status === 'error' && fileData.error) statusEl.title = fileData.error; else statusEl.removeAttribute('title');
                }
            }
        }
        // Rebind buttons to ensure they work after DOM rebuild
        for (const [, fileData] of this.files.entries()) {
            const item = document.getElementById(`file-${fileData.id}`);
            if (!item) continue;
            const verifyBtn = item.querySelector('.file-action-btn.verify');
            const deleteBtn = item.querySelector('.file-action-btn.delete');
            if (verifyBtn) verifyBtn.onclick = () => this.verifyFile(fileData.id);
            if (deleteBtn) deleteBtn.onclick = () => this.deleteFile(fileData.id);
        }
    }

    /**
     * Update file in UI
     */
    updateFileUI(fileId) {
        const fileItem = document.getElementById(`file-${fileId}`);
        if (!fileItem) return;

        const fileData = this.files.get(fileId);
        if (!fileData) return;

        const statusElement = fileItem.querySelector('.file-status');
        statusElement.className = `file-status ${fileData.status}`;
        statusElement.textContent = fileData.status;
        if (fileData.status === 'error' && fileData.error) {
            statusElement.title = fileData.error;
        } else {
            statusElement.removeAttribute('title');
        }

        // Update verify button based on status
        const verifyBtn = fileItem.querySelector('.file-action-btn.verify');
        if (fileData.status === 'verified' || fileData.status === 'corrupted') {
            verifyBtn.textContent = 'Re-verify';
        } else if (fileData.status === 'verifying') {
            verifyBtn.textContent = 'Verifying...';
            verifyBtn.disabled = true;
        } else {
            verifyBtn.textContent = 'Verify';
            verifyBtn.disabled = false;
        }
    }

    /**
     * Delete file
     */
    deleteFile(fileId) {
        if (confirm('Are you sure you want to delete this file?')) {
            this.files.delete(fileId);
            
            const fileItem = document.getElementById(`file-${fileId}`);
            if (fileItem) fileItem.remove();
            
            this.updateSystemStats();
            this.updateDashboard();
            this.saveToStorage();
            this.addActivity(`Deleted file ${fileId}`, 'delete');
        }
    }

    /**
     * Initialize dashboard
     */
    initializeDashboard() {
        // Dashboard will be updated by updateDashboard()
    }

    /**
     * Update dashboard with current stats
     */
    updateDashboard() {
        this.updateSystemStats();
        const setText = (id, value) => { const el = document.getElementById(id); if (el) el.textContent = value; };
        setText('totalFiles', this.systemStats.totalFiles);
        setText('verifiedFiles', this.systemStats.verifiedFiles);
        setText('corruptedFiles', this.systemStats.corruptedFiles);
        setText('systemHealth', `${this.systemStats.successRate}%`);
        setText('avgVerifyTime', `${this.systemStats.avgVerifyTime.toFixed(2)}ms`);
        setText('totalDataSize', this.formatFileSize(this.systemStats.totalDataSize));
        setText('successRate', `${this.systemStats.successRate}%`);
        this.renderActivityLog();
    }

    /**
     * Render activity log from persisted entries
     */
    renderActivityLog() {
        const activityLog = document.getElementById('activityLog');
        if (!activityLog) return;
        activityLog.innerHTML = '';
        const entries = (this.activityEntries || []).slice(-50).reverse();
        for (const entry of entries) {
            const item = document.createElement('div');
            item.className = 'activity-item';
            const icon = this.getActivityIcon(entry.type || 'info');
            const time = entry.timestamp ? new Date(entry.timestamp).toLocaleTimeString() : new Date().toLocaleTimeString();
            item.innerHTML = `<i class="${icon}"></i><span>${entry.message}</span><span class="activity-time">${time}</span>`;
            activityLog.appendChild(item);
        }
    }

    /**
     * Update system statistics
     */
    updateSystemStats() {
        let totalFiles = 0;
        let verifiedFiles = 0;
        let corruptedFiles = 0;
        let totalDataSize = 0;
        let totalVerifyTime = 0;
        let verifyCount = 0;

        for (const fileData of this.files.values()) {
            if (!fileData) continue;
            totalFiles++;
            totalDataSize += Number.isFinite(fileData.size) ? fileData.size : 0;
            
            if (fileData.status === 'verified') {
                verifiedFiles++;
            } else if (fileData.status === 'corrupted') {
                corruptedFiles++;
            }
            
            if (fileData.verificationResult && Number.isFinite(fileData.verificationResult.verifyTime)) {
                totalVerifyTime += fileData.verificationResult.verifyTime;
                verifyCount++;
            }
        }

        this.systemStats = {
            totalFiles,
            verifiedFiles,
            corruptedFiles,
            totalDataSize,
            avgVerifyTime: verifyCount > 0 ? totalVerifyTime / verifyCount : 0,
            successRate: totalFiles > 0 ? Math.round((verifiedFiles / totalFiles) * 100) : 100
        };
    }

    /**
     * Add activity to log
     */
    addActivity(message, type = 'info') {
        // Persist entry
        const entry = { message, type, timestamp: new Date().toISOString() };
        this.activityEntries.push(entry);
        if (this.activityEntries.length > 200) this.activityEntries.shift();
        this.saveToStorage();

        // Render if on a page with an activity log
        const activityLog = document.getElementById('activityLog');
        if (activityLog) {
            const activityItem = document.createElement('div');
            activityItem.className = 'activity-item';
            const icon = this.getActivityIcon(type);
            const time = new Date(entry.timestamp).toLocaleTimeString();
            activityItem.innerHTML = `<i class="${icon}"></i><span>${message}</span><span class="activity-time">${time}</span>`;
            activityLog.insertBefore(activityItem, activityLog.firstChild);
            while (activityLog.children.length > 50) activityLog.removeChild(activityLog.lastChild);
        }
    }

    /**
     * Get activity icon based on type
     */
    getActivityIcon(type) {
        const icons = {
            upload: 'fas fa-upload',
            verify: 'fas fa-shield-alt',
            success: 'fas fa-check-circle',
            error: 'fas fa-times-circle',
            delete: 'fas fa-trash',
            system: 'fas fa-cog'
        };
        return icons[type] || 'fas fa-info-circle';
    }

    /**
     * Generate unique file ID
     */
    generateFileId() {
        return 'file_' + Date.now() + '_' + Math.random().toString(36).substr(2, 9);
    }

    /**
     * Format file size
     */
    formatFileSize(bytes) {
        if (!Number.isFinite(bytes) || bytes <= 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }

    /**
     * Save data to localStorage
     */
    saveToStorage() {
        const replacer = (_, value) => (typeof value === 'bigint' ? value.toString() : value);
        const buildSerializable = (maxEntries = 100) => {
            const filesLight = [];
            for (const [, f] of this.files.entries()) {
                filesLight.push({
                    id: f.id,
                    name: f.name,
                    size: f.size,
                    type: f.type,
                    uploadTime: f.uploadTime,
                    status: f.status || 'ready',
                    verificationResult: f.verificationResult ? {
                        success: !!f.verificationResult.success,
                        verifyTime: f.verificationResult.verifyTime || 0,
                        timestamp: f.verificationResult.timestamp || null,
                        challengeSize: f.verificationResult.challengeSize || 0
                    } : null
                });
            }
            const verHist = (this.verificationHistory || []).slice(-maxEntries);
            const act = (this.activityEntries || []).slice(-maxEntries);
            return {
                files: filesLight,
                verificationHistory: verHist,
                systemStats: this.systemStats,
                activityEntries: act
            };
        };
        try {
            localStorage.setItem('edasvic_dynamic_data', JSON.stringify(buildSerializable(100), replacer));
        } catch (e) {
            try {
                localStorage.setItem('edasvic_dynamic_data', JSON.stringify(buildSerializable(30), replacer));
            } catch (e2) {
                console.warn('Persistence disabled: storage quota exceeded');
            }
        }
    }

    /**
     * Load data from localStorage
     */
    loadFromStorage() {
        try {
            const data = localStorage.getItem('edasvic_dynamic_data');
            if (data) {
                const parsed = JSON.parse(data);
                this.files = new Map();
                const pf = parsed.files || [];
                if (pf.length && Array.isArray(pf[0]) && pf[0].length === 2) {
                    // Old format: Map entries
                    this.files = new Map(pf);
                } else {
                    // New lightweight format: array of objects
                    pf.forEach(f => {
                        if (!f) return;
                        this.files.set(f.id, {
                            id: f.id,
                            name: f.name,
                            size: f.size,
                            type: f.type,
                            uploadTime: f.uploadTime,
                            status: f.status || 'ready',
                            chunks: undefined,
                            authenticators: undefined,
                            byteHash: f.byteHash || null,
                            verificationResult: f.verificationResult || null
                        });
                    });
                }
                this.verificationHistory = parsed.verificationHistory || [];
                this.systemStats = parsed.systemStats || this.systemStats;
                this.activityEntries = parsed.activityEntries || [];
            }
        } catch (error) {
            console.error('Error loading from storage:', error);
        }
    }

    /**
     * Export verification report
     */
    exportReport() {
        const report = {
            timestamp: new Date().toISOString(),
            systemStats: this.systemStats,
            files: Array.from(this.files.values()).map(file => ({
                name: file.name,
                size: file.size,
                status: file.status,
                verificationResult: file.verificationResult
            })),
            verificationHistory: this.verificationHistory
        };
        
        const blob = new Blob([JSON.stringify(report, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `edasvic_report_${new Date().toISOString().split('T')[0]}.json`;
        a.click();
        URL.revokeObjectURL(url);
    }

    /**
     * Clear all data
     */
    clearAllData() {
        if (confirm('Are you sure you want to clear all data? This action cannot be undone.')) {
            this.files.clear();
            this.verificationHistory = [];
            this.updateSystemStats();
            this.saveToStorage();
            
            // Clear UI
            const fileList = document.getElementById('fileList');
            if (fileList) {
                fileList.innerHTML = '<div class="no-files">No files uploaded yet</div>';
            }
            
            this.updateDashboard();
            this.addActivity('All data cleared', 'system');
        }
    }
}

// Initialize global dynamic system
const dynamicSystem = new DynamicDataManager();

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    try {
        dynamicSystem.initialize();
    } catch (error) {
        console.error('Error initializing dynamic system:', error);
    }
});

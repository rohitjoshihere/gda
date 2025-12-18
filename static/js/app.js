/**
 * Governance Drafting Agent (GDA) - Frontend Logic
 */

// State
let selectedLanguage = 'en';

// DOM Elements
const documentTypeSelect = document.getElementById('document-type');
const departmentInput = document.getElementById('department');
const subjectInput = document.getElementById('subject');
const inputDataTextarea = document.getElementById('input-data');
const languageInput = document.getElementById('language');
const langButtons = document.querySelectorAll('.lang-btn');
const generateBtn = document.getElementById('generate-btn');
const outputSection = document.getElementById('output-section');
const metadataSection = document.getElementById('metadata-section');
const draftOutput = document.getElementById('draft-output');
const loadingOverlay = document.getElementById('loading-overlay');
const copyBtn = document.getElementById('copy-btn');
const downloadBtn = document.getElementById('download-btn');
const newDraftBtn = document.getElementById('new-draft-btn');
const charCount = document.getElementById('char-count');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
    checkSystemHealth();
});

/**
 * Initialize all event listeners
 */
function initializeEventListeners() {
    // Language selection
    langButtons.forEach(btn => {
        btn.addEventListener('click', () => handleLanguageSelection(btn));
    });

    // Character count
    inputDataTextarea.addEventListener('input', updateCharacterCount);

    // Generate button
    generateBtn.addEventListener('click', handleGenerate);

    // Output actions
    copyBtn.addEventListener('click', handleCopy);
    downloadBtn.addEventListener('click', handleDownload);
    newDraftBtn.addEventListener('click', handleNewDraft);

    // Enter key in text inputs
    [departmentInput, subjectInput].forEach(input => {
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                inputDataTextarea.focus();
            }
        });
    });
}

/**
 * Handle language button selection
 */
function handleLanguageSelection(btn) {
    langButtons.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    selectedLanguage = btn.dataset.lang;
    languageInput.value = selectedLanguage;
}

/**
 * Update character count
 */
function updateCharacterCount() {
    const count = inputDataTextarea.value.length;
    charCount.textContent = count.toLocaleString();
}

/**
 * Validate form
 */
function validateForm() {
    const errors = [];

    if (!documentTypeSelect.value) {
        errors.push('Please select a document type');
    }

    if (!inputDataTextarea.value.trim()) {
        errors.push('Please provide content details/points');
    }

    if (errors.length > 0) {
        showNotification(errors.join('\n'), 'error');
        return false;
    }

    return true;
}

/**
 * Handle generate button click
 */
async function handleGenerate() {
    if (!validateForm()) return;

    // Show loading
    setLoading(true);

    // Prepare data
    const requestData = {
        document_type: documentTypeSelect.value,
        language: selectedLanguage,
        input_data: inputDataTextarea.value.trim(),
        department: departmentInput.value.trim() || null,
        subject: subjectInput.value.trim() || null
    };

    try {
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestData)
        });

        const data = await response.json();

        if (data.success && data.result.status === 'success') {
            displayResult(data.result);
            showNotification('Draft generated successfully!', 'success');
        } else {
            throw new Error(data.error || 'Failed to generate draft');
        }

    } catch (error) {
        console.error('Error:', error);
        showNotification(`Error: ${error.message}`, 'error');
    } finally {
        setLoading(false);
    }
}

/**
 * Display generated result
 */
function displayResult(result) {
    // Display metadata
    displayMetadata(result.metadata);

    // Display draft
    draftOutput.textContent = result.draft;

    // Show output section
    outputSection.style.display = 'block';

    // Scroll to output
    outputSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/**
 * Display metadata
 */
function displayMetadata(metadata) {
    const metadataHTML = `
        <div class="metadata-item">
            <span class="metadata-label">📋 Document Type:</span>
            <span class="metadata-value">${metadata.document_type}</span>
        </div>
        <div class="metadata-item">
            <span class="metadata-label">🌐 Language:</span>
            <span class="metadata-value">${metadata.language}</span>
        </div>
        <div class="metadata-item">
            <span class="metadata-label">🏢 Department:</span>
            <span class="metadata-value">${metadata.department}</span>
        </div>
        <div class="metadata-item">
            <span class="metadata-label">💡 Subject:</span>
            <span class="metadata-value">${metadata.subject}</span>
        </div>
        <div class="metadata-item">
            <span class="metadata-label">🕐 Generated:</span>
            <span class="metadata-value">${metadata.generated_at}</span>
        </div>
    `;

    metadataSection.innerHTML = metadataHTML;
}

/**
 * Handle copy to clipboard
 */
async function handleCopy() {
    const text = draftOutput.textContent;

    try {
        await navigator.clipboard.writeText(text);
        showNotification('Draft copied to clipboard!', 'success');

        // Visual feedback
        copyBtn.innerHTML = '<span class="btn-icon">✅</span> Copied!';
        setTimeout(() => {
            copyBtn.innerHTML = '<span class="btn-icon">📋</span> Copy';
        }, 2000);

    } catch (error) {
        console.error('Copy failed:', error);

        // Fallback method
        const textarea = document.createElement('textarea');
        textarea.value = text;
        document.body.appendChild(textarea);
        textarea.select();
        document.execCommand('copy');
        document.body.removeChild(textarea);

        showNotification('Draft copied to clipboard!', 'success');
    }
}

/**
 * Handle download
 */
function handleDownload() {
    const text = draftOutput.textContent;
    const metadata = metadataSection.textContent.trim();

    // Get document type for filename
    const docType = documentTypeSelect.options[documentTypeSelect.selectedIndex].text
        .replace(/\s+/g, '_')
        .toLowerCase();

    const timestamp = new Date().toISOString().split('T')[0];
    const filename = `${docType}_${timestamp}.txt`;

    // Create full content with metadata
    const fullContent = `${metadata}\n\n${'='.repeat(70)}\n\n${text}`;

    // Create blob and download
    const blob = new Blob([fullContent], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    showNotification('Draft downloaded successfully!', 'success');
}

/**
 * Handle new draft
 */
function handleNewDraft() {
    // Clear form
    documentTypeSelect.value = '';
    departmentInput.value = '';
    subjectInput.value = '';
    inputDataTextarea.value = '';
    updateCharacterCount();

    // Hide output
    outputSection.style.display = 'none';

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });

    // Focus on document type
    documentTypeSelect.focus();
}

/**
 * Set loading state
 */
function setLoading(isLoading) {
    if (isLoading) {
        generateBtn.disabled = true;
        generateBtn.classList.add('loading');
        loadingOverlay.style.display = 'flex';
    } else {
        generateBtn.disabled = false;
        generateBtn.classList.remove('loading');
        loadingOverlay.style.display = 'none';
    }
}

/**
 * Show notification
 */
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem 1.5rem;
        background: ${type === 'success' ? '#4ade80' : type === 'error' ? '#ef4444' : '#3b82f6'};
        color: white;
        border-radius: 12px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
        z-index: 10000;
        font-weight: 500;
        max-width: 400px;
        animation: slideInRight 0.3s ease;
    `;

    notification.textContent = message;

    // Add to body
    document.body.appendChild(notification);

    // Remove after 4 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 4000);

    // Add animations if not already added
    if (!document.getElementById('notification-animations')) {
        const style = document.createElement('style');
        style.id = 'notification-animations';
        style.textContent = `
            @keyframes slideInRight {
                from {
                    transform: translateX(400px);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
            @keyframes slideOutRight {
                from {
                    transform: translateX(0);
                    opacity: 1;
                }
                to {
                    transform: translateX(400px);
                    opacity: 0;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

/**
 * Check system health
 */
async function checkSystemHealth() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();

        if (data.status === 'healthy') {
            document.getElementById('system-status').textContent = 'System Ready';
        } else {
            document.getElementById('system-status').textContent = 'System Issue';
        }
    } catch (error) {
        console.error('Health check failed:', error);
        document.getElementById('system-status').textContent = 'Offline';
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to generate
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        if (!generateBtn.disabled) {
            handleGenerate();
        }
    }

    // Escape to close output (new draft)
    if (e.key === 'Escape' && outputSection.style.display !== 'none') {
        handleNewDraft();
    }
});

/**
 * API Documentation Interactive Features
 */

// Test specific endpoint
function testEndpoint(endpoint) {
    const fullUrl = window.location.origin + endpoint;
    
    // Show loading state
    showTestResult('Loading...', 'info');
     
    fetch(endpoint)
        .then(response => {
            if (!response.ok) {
                return response.json().then(err => {
                    throw new Error(`${response.status}: ${err.message || err.error || 'Unknown error'}`);
                });
            }
            return response.json();
        })
        .then(data => {
            showTestResult(JSON.stringify(data, null, 2), 'success');
        })
        .catch(error => {
            showTestResult(`Error: ${error.message}`, 'error');
        });
}

// Test custom endpoint from input
function testCustomEndpoint() {
    const endpoint = document.getElementById('testUrl').value.trim();
    if (!endpoint) {
        showTestResult('Please enter an endpoint URL', 'error');
        return;
    }
    
    // Ensure endpoint starts with /api/
    const cleanEndpoint = endpoint.startsWith('/') ? endpoint : '/' + endpoint;
    testEndpoint(cleanEndpoint);
}

// Show test result
function showTestResult(content, type = 'info') {
    const resultDiv = document.getElementById('testResult');
    const outputPre = document.getElementById('testOutput');
    
    if (resultDiv && outputPre) {
        outputPre.textContent = content;
        resultDiv.style.display = 'block';
        
        // Scroll to result
        resultDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    } else {
        // Fallback: create a temporary alert
        const alertClass = type === 'success' ? 'alert-success' : 
                          type === 'error' ? 'alert-danger' : 'alert-info';
        
        const alertHtml = `
            <div class="alert ${alertClass} alert-dismissible fade show mt-3" role="alert">
                <pre class="mb-0" style="white-space: pre-wrap;">${content}</pre>
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            </div>
        `;
        
        // Insert after the button that was clicked
        const button = event.target;
        button.insertAdjacentHTML('afterend', alertHtml);
    }
}

// Smooth scrolling for navigation links
document.addEventListener('DOMContentLoaded', function() {
    // Handle navigation links
    const navLinks = document.querySelectorAll('a[href^="#"]');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href').substring(1);
            const targetElement = document.getElementById(targetId);
            
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
                
                // Update URL without triggering page reload
                history.pushState(null, null, `#${targetId}`);
            }
        });
    });
    
    // Handle Enter key in test URL input
    const testUrlInput = document.getElementById('testUrl');
    if (testUrlInput) {
        testUrlInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                testCustomEndpoint();
            }
        });
    }
    
    // Highlight current section in navigation
    const observerOptions = {
        root: null,
        rootMargin: '-20% 0px -80% 0px',
        threshold: 0
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // Update active nav link
                const navLinks = document.querySelectorAll('.list-group-item-action');
                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${entry.target.id}`) {
                        link.classList.add('active');
                    }
                });
            }
        });
    }, observerOptions);
    
    // Observe all sections
    const sections = document.querySelectorAll('section[id]');
    sections.forEach(section => {
        observer.observe(section);
    });
});

// Copy code to clipboard functionality
function copyToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(() => {
            showTemporaryToast('Copied to clipboard!', 'success');
        }).catch(err => {
            console.error('Failed to copy: ', err);
            showTemporaryToast('Failed to copy', 'error');
        });
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        textArea.style.position = 'fixed';
        textArea.style.left = '-999999px';
        textArea.style.top = '-999999px';
        document.body.appendChild(textArea);
        textArea.focus();
        textArea.select();
        
        try {
            document.execCommand('copy');
            showTemporaryToast('Copied to clipboard!', 'success');
        } catch (err) {
            console.error('Failed to copy: ', err);
            showTemporaryToast('Failed to copy', 'error');
        } finally {
            textArea.remove();
        }
    }
}

// Show temporary toast notification
function showTemporaryToast(message, type = 'info') {
    const toastId = 'temp-toast-' + Date.now();
    const alertClass = type === 'success' ? 'alert-success' : 
                      type === 'error' ? 'alert-danger' : 'alert-info';
    
    const toastHtml = `
        <div id="${toastId}" class="alert ${alertClass} alert-dismissible fade show position-fixed" 
             style="top: 20px; right: 20px; z-index: 9999; min-width: 250px;" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    document.body.insertAdjacentHTML('beforeend', toastHtml);
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
        const toast = document.getElementById(toastId);
        if (toast) {
            toast.remove();
        }
    }, 3000);
}

// Add copy buttons to code blocks
document.addEventListener('DOMContentLoaded', function() {
    const codeBlocks = document.querySelectorAll('pre code');
    codeBlocks.forEach((block, index) => {
        // Skip if already has a copy button
        if (block.parentElement.querySelector('.copy-btn')) return;
        
        const button = document.createElement('button');
        button.className = 'btn btn-sm btn-outline-light copy-btn';
        button.innerHTML = '<i data-feather="copy"></i>';
        button.style.position = 'absolute';
        button.style.top = '8px';
        button.style.right = '8px';
        button.style.opacity = '0.7';
        button.title = 'Copy to clipboard';
        
        button.addEventListener('click', () => {
            copyToClipboard(block.textContent);
        });
        
        // Make parent position relative
        block.parentElement.style.position = 'relative';
        block.parentElement.appendChild(button);
        
        // Show/hide button on hover
        block.parentElement.addEventListener('mouseenter', () => {
            button.style.opacity = '1';
        });
        
        block.parentElement.addEventListener('mouseleave', () => {
            button.style.opacity = '0.7';
        });
    });
    
    // Re-initialize feather icons for dynamically added copy buttons
    if (typeof feather !== 'undefined') {
        feather.replace();
    }
});

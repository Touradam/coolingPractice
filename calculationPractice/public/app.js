const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendButton = document.getElementById('send-button');
const resetButton = document.getElementById('reset-button');

let isLoading = false;

function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'assistant-message'}`;
    
    if (isUser) {
        messageDiv.textContent = content;
    } else {
        messageDiv.innerHTML = formatMessage(content);
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function formatMessage(text) {
    text = text.replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
    
    text = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    text = text.replace(/\*(.*?)\*/g, '<em>$1</em>');
    
    text = text.replace(/\n/g, '<br>');
    
    return text;
}

async function sendMessage() {
    const message = userInput.value.trim();
    
    if (!message || isLoading) return;
    
    addMessage(message, true);
    userInput.value = '';
    
    isLoading = true;
    sendButton.disabled = true;
    sendButton.innerHTML = 'Sending... <span class="loading"></span>';
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message }),
        });
        
        if (!response.ok) {
            throw new Error('Failed to get response');
        }
        
        const data = await response.json();
        addMessage(data.message, false);
        
    } catch (error) {
        console.error('Error:', error);
        addMessage('Sorry, there was an error communicating with the server. Please check your API key and try again.', false);
    } finally {
        isLoading = false;
        sendButton.disabled = false;
        sendButton.textContent = 'Send';
    }
}

async function resetConversation() {
    if (!confirm('Are you sure you want to reset the conversation? This will clear all chat history.')) {
        return;
    }
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ reset: true }),
        });
        
        if (response.ok) {
            chatMessages.innerHTML = `
                <div class="welcome-message">
                    <h3>Welcome to Your Engineering Design Tutorial</h3>
                    <p>This AI tutor will guide you through designing a Solar Direct Drive Freezer with Integrated Ice Bank.</p>
                    <p>Type "Let's begin" or ask any question to start your learning journey through the 8 design modules.</p>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to reset conversation');
    }
}

sendButton.addEventListener('click', sendMessage);
resetButton.addEventListener('click', resetConversation);

userInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});

userInput.focus();

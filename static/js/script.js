document.addEventListener('DOMContentLoaded', function() {
    const testButton = document.getElementById('test-connection');
    const statusResult = document.getElementById('status-result');
    const notificationForm = document.getElementById('notification-form');
    const notificationResult = document.getElementById('notification-result');

    testButton.addEventListener('click', async function() {
        testButton.disabled = true;
        testButton.textContent = 'Проверка...';
        statusResult.innerHTML = '';

        try {
            const response = await fetch('/api/test');
            const data = await response.json();

            if (data.success) {
                statusResult.innerHTML = `
                    <div class="result-box success">
                        ✅ Подключение успешно!<br>
                        Бот: <strong>${data.bot_name}</strong> (@${data.bot_username})
                    </div>
                `;
            } else {
                statusResult.innerHTML = `
                    <div class="result-box error">
                        ❌ Ошибка: ${data.error}
                    </div>
                `;
            }
        } catch (error) {
            statusResult.innerHTML = `
                <div class="result-box error">
                    ❌ Ошибка подключения: ${error.message}
                </div>
            `;
        } finally {
            testButton.disabled = false;
            testButton.textContent = 'Проверить подключение';
        }
    });

    notificationForm.addEventListener('submit', async function(e) {
        e.preventDefault();

        const formData = {
            title: document.getElementById('video-title').value,
            url: document.getElementById('video-url').value,
            description: document.getElementById('description').value
        };

        const submitButton = notificationForm.querySelector('button[type="submit"]');
        submitButton.disabled = true;
        submitButton.textContent = 'Отправка...';

        try {
            const response = await fetch('/api/send', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });

            const data = await response.json();

            if (data.success) {
                notificationResult.className = 'result-box success';
                notificationResult.textContent = '✅ ' + data.message;
                notificationForm.reset();
            } else {
                notificationResult.className = 'result-box error';
                notificationResult.textContent = '❌ ' + data.error;
            }
        } catch (error) {
            notificationResult.className = 'result-box error';
            notificationResult.textContent = '❌ Ошибка: ' + error.message;
        } finally {
            submitButton.disabled = false;
            submitButton.textContent = '📤 Отправить уведомление';
        }
    });
});

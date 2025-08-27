        let currentTicketNumbers = {
            'RFR': 6,
            'PRT': 12,
            'SUP': 3,
            'OUT': 8
        };

        function showScreen(screenId) {
            // Hide all screens
            const screens = document.querySelectorAll('.screen');
            screens.forEach(screen => screen.classList.remove('active'));
            
            // Show selected screen
            document.getElementById(screenId).classList.add('active');
        }

        function showSchedule(sectorName, presentialHours, phoneHours) {
            document.getElementById('sector-name').textContent = 'HORÁRIOS: ' + sectorName.toUpperCase();
            document.getElementById('presential-schedule').textContent = presentialHours;
            document.getElementById('phone-schedule').textContent = phoneHours;
            showScreen('schedule-display');
        }

        function generateTicket(prefix, serviceName) {
            // Show generating screen
            showScreen('ticket-generating');
            
            // Simulate ticket generation
            setTimeout(() => {
                currentTicketNumbers[prefix]++;
                const ticketNumber = prefix + String(currentTicketNumbers[prefix]).padStart(3, '0');
                document.getElementById('ticket-number').textContent = ticketNumber;
                
                // Simulate printing
                simulatePrint(`Senha: ${ticketNumber}\nServiço: ${serviceName}\nData: ${new Date().toLocaleString('pt-BR')}`);
                
                showScreen('ticket-ready');
            }, 3000);
        }

        function printInfo() {
            const sectorName = document.getElementById('sector-name').textContent;
            const presentialSchedule = document.getElementById('presential-schedule').textContent;
            const phoneSchedule = document.getElementById('phone-schedule').textContent;
            
            const printContent = `${sectorName}\n\nAtendimento Presencial:\n${presentialSchedule}\n\nAtendimento Telefônico:\n${phoneSchedule}\n\nImpresso em: ${new Date().toLocaleString('pt-BR')}`;
            
            simulatePrint(printContent);
        }

        function generateQR() {
            alert('QR Code gerado! (Funcionalidade simulada)\n\nEscaneie o código para salvar as informações no seu celular.');
        }

        function simulatePrint(content) {
            console.log('Imprimindo:', content);
            // Here you would integrate with actual printer
            alert('Documento impresso com sucesso!\n\n(Simulação - integrar com impressora real)');
        }

        function toggleHighContrast() {
            document.body.style.filter = document.body.style.filter ? '' : 'contrast(1.5) brightness(1.2)';
        }

        function toggleFontSize() {
            const currentSize = parseFloat(getComputedStyle(document.body).fontSize);
            document.body.style.fontSize = currentSize >= 20 ? '16px' : '20px';
        }

        function readScreen() {
            // Simulate screen reader
            const activeScreen = document.querySelector('.screen.active');
            const text = activeScreen.textContent.replace(/\s+/g, ' ').trim();
            
            if ('speechSynthesis' in window) {
                const utterance = new SpeechSynthesisUtterance(text);
                utterance.lang = 'pt-BR';
                speechSynthesis.speak(utterance);
            } else {
                alert('Leitura de tela ativada!\n\n(Funcionalidade simulada - requer integração com leitor de tela)');
            }
        }

        function adminLogin() {
            const password = prompt('Digite a senha de administrador:');
            if (password === 'admin') {
                alert('Acesso administrativo concedido!\n\n(Funcionalidade a ser implementada)');
            } else if (password !== null) {
                alert('Senha incorreta!');
            }
        }

        // Auto-return to welcome screen after inactivity
        let inactivityTimer;
        function resetInactivityTimer() {
            clearTimeout(inactivityTimer);
            inactivityTimer = setTimeout(() => {
                showScreen('welcome-screen');
            }, 120000); // 2 minutes
        }

        // Reset timer on any user interaction
        document.addEventListener('click', resetInactivityTimer);
        document.addEventListener('touch', resetInactivityTimer);

        // Initialize
        resetInactivityTimer();
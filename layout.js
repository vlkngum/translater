// Layout Header Component
class Layout {
    constructor() {
        this.init();
    }

    init() {
        this.createHeader();
        this.setActivePage();
    }

    createHeader() {
        const headerHTML = `
            <!-- Header -->
            <header class="fixed top-0 left-0 right-0 z-50 bg-black/80 backdrop-blur-sm border-b border-white/10">
                <nav class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div class="flex justify-between items-center py-4">
                        <div class="flex items-center">
                            <h1 class="text-xl font-bold text-white">Canlı Ses Tanıma</h1>
                        </div>
                        <div class="flex items-center space-x-4">
                            <a href="index.html" class="nav-link text-white/70 hover:text-white px-3 py-2 rounded-lg hover:bg-white/5 transition-colors" data-page="transcript">Transkript</a>
                            <a href="translate.html" class="nav-link text-white/70 hover:text-white px-3 py-2 rounded-lg hover:bg-white/5 transition-colors" data-page="translate">Çeviri</a>
                            <a href="system-audio.html" class="nav-link text-white/70 hover:text-white px-3 py-2 rounded-lg hover:bg-white/5 transition-colors" data-page="system-audio">Sistem Sesleri</a>
                        </div>
                    </div>
                </nav>
            </header>
        `;

        // Header'ı body'nin başına ekle
        document.body.insertAdjacentHTML('afterbegin', headerHTML);
    }

    setActivePage() {
        // Mevcut sayfayı belirle
        const currentPage = this.getCurrentPage();
        
        // Nav linklerini güncelle
        const navLinks = document.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            const page = link.getAttribute('data-page');
            if (page === currentPage) {
                // Aktif sayfa
                link.classList.remove('text-white/70', 'hover:bg-white/5');
                link.classList.add('text-white', 'bg-white/10');
            } else {
                // Pasif sayfa
                link.classList.remove('text-white', 'bg-white/10');
                link.classList.add('text-white/70', 'hover:bg-white/5');
            }
        });
    }

    getCurrentPage() {
        const path = window.location.pathname;
        const filename = path.split('/').pop();
        
        if (filename === 'index.html' || filename === '') {
            return 'transcript';
        } else if (filename === 'translate.html') {
            return 'translate';
        } else if (filename === 'system-audio.html') {
            return 'system-audio';
        }
        
        return 'transcript'; // default
    }

    // Header'dan sonra main content için padding ekle
    addMainContentPadding() {
        const mainContent = document.querySelector('main, .main-content, .pt-20');
        if (mainContent) {
            mainContent.classList.add('pt-20');
        } else {
            // Eğer main content yoksa body'ye padding ekle
            document.body.style.paddingTop = '80px';
        }
    }
}

// Sayfa yüklendiğinde layout'u başlat
document.addEventListener('DOMContentLoaded', () => {
    const layout = new Layout();
    layout.addMainContentPadding();
});

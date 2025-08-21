(() => {
  const trackingForm = document.getElementById('trackingForm');
  const trackingNumberInput = document.getElementById('trackingNumber');
  const trackingResult = document.getElementById('trackingResult');

  const contactForm = document.getElementById('contactForm');
  const contactStatus = document.getElementById('contactStatus');

  function isContainerNumberValid(value) {
    if (!value) return false;
    const normalized = value.toUpperCase().replace(/\s+/g, '');
    const containerRegex = /^[A-Z]{4}\d{7}$/; // ISO 6346 basit doğrulama (kontrol hanesi yok)
    return containerRegex.test(normalized);
  }

  function buildTimelineHtml(steps) {
    return '<ul class="timeline">' + steps.map(step => `<li>${step}</li>`).join('') + '</ul>';
  }

  function mockTracking(number) {
    const seed = number.charCodeAt(0) + number.length;
    const delayed = seed % 5 === 0;

    const stepsBase = [
      'Rezervasyon oluşturuldu',
      'Konteyner boş teslim alındı',
      'Yükleme limanına giriş yapıldı',
      'Gemide yüklendi',
      'Varış limanına ulaştı',
      'İthalat gümrükleme işlemleri',
      'Konteyner kapı teslim hazır'
    ];

    const statusBadge = delayed
      ? '<span class="badge warn">⏱️ Gecikme Riski</span>'
      : '<span class="badge ok">✅ Zamanında</span>';

    const progress = (seed % stepsBase.length) + 1;
    const steps = stepsBase.slice(0, progress);

    return `
      <div class="result-header">
        <div>
          <strong>${number.toUpperCase()}</strong>
        </div>
        ${statusBadge}
      </div>
      ${buildTimelineHtml(steps)}
    `;
  }

  trackingForm?.addEventListener('submit', (e) => {
    e.preventDefault();
    const num = trackingNumberInput.value.trim();

    if (!isContainerNumberValid(num)) {
      trackingResult.innerHTML = '<div class="badge warn">❌ Geçersiz numara. Örn: ABCD1234567</div>';
      return;
    }

    trackingResult.innerHTML = '<div class="badge ok">🔎 Sorgulanıyor...</div>';
    setTimeout(() => {
      trackingResult.innerHTML = mockTracking(num);
    }, 650);
  });

  contactForm?.addEventListener('submit', (e) => {
    e.preventDefault();
    const fd = new FormData(contactForm);
    const name = String(fd.get('name') || '').trim();
    const email = String(fd.get('email') || '').trim();
    const message = String(fd.get('message') || '').trim();

    if (!name || !email || !message) {
      contactStatus.textContent = 'Lütfen tüm alanları doldurun.';
      contactStatus.style.color = '#ffc7c7';
      return;
    }

    contactStatus.textContent = 'Gönderiliyor...';
    contactStatus.style.color = '';

    setTimeout(() => {
      contactStatus.textContent = 'Teşekkürler! En kısa sürede sizinle iletişime geçeceğiz.';
    }, 600);
  });
})();



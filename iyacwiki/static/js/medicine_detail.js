document.addEventListener('DOMContentLoaded', function () {
    // 모달 열기/닫기 관련
    const openModalButton = document.getElementById('openModalButton');
    const closeModalButton = document.getElementById('closeModalButton');
    const modal = document.getElementById('modal');
    const videoPlayer = document.getElementById('videoPlayer');

    openModalButton?.addEventListener('click', function () {
        modal.classList.remove('hidden');
    });

    closeModalButton?.addEventListener('click', function () {
        modal.classList.add('hidden');
        if (videoPlayer) {
            videoPlayer.pause();
            videoPlayer.currentTime = 0;
        }
    });

    modal?.addEventListener('click', function (event) {
        if (event.target === modal) {
            modal.classList.add('hidden');
            if (videoPlayer) {
                videoPlayer.pause();
                videoPlayer.currentTime = 0;
            }
        }
    });

    // 앱스토어 연결 버튼 클릭 시 링크로 이동
    function setStoreLink() {
        var userAgent = navigator.userAgent || navigator.vendor || window.opera;
        var storeLink = document.getElementById('store-link');
        if (/iPad|iPhone|iPod|Macintosh|MacIntel|MacPPC|Mac68K/.test(userAgent) && !window.MSStream) {
            // iOS or Mac
            storeLink.href = 'https://apps.apple.com/kr/app/%EC%95%84%EC%9D%B4%EC%95%BD-%EC%89%BD%EA%B3%A0-%ED%8E%B8%ED%95%9C-%EC%95%BD-%EA%B4%80%EB%A6%AC-%EC%95%8C%EB%A6%BC-%ED%98%88%EB%8B%B9-%EC%95%BD%EC%82%AC-%EA%B4%80%EB%A6%AC/id6467175742';
        } else {
            // 안드로이드, Windows 등
            storeLink.href = 'https://play.google.com/store/apps/details?id=kr.co.hdmedi.iyac';
        }
    }

    setStoreLink();

    // 주의사항 다섯 가지로 요약하는 토글
    const radios = document.querySelectorAll('input[name="status"]');
    const contentSections = document.querySelectorAll('.content-section');
    function updateContent() {
        contentSections.forEach(section => section.classList.add('hidden'));
        const selectedRadio = document.querySelector('input[name="status"]:checked');
        const targetId = selectedRadio.getAttribute('data-target');
        document.getElementById(targetId).classList.remove('hidden');
        dropdownDefaultText.textContent = selectedRadio.value;
    }
    radios.forEach(radio => radio.addEventListener('change', updateContent));

    updateContent();
});
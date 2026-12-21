// AOS.init({
//     duration: 1000, // Animation duration
//     easing: 'ease-in-out',
//     once: false // Animation happens only once
// });
document.addEventListener("DOMContentLoaded", function () {
    AOS.refresh();
    AOS.init();
});
 function playVideo() {
    var video = document.getElementById("videoPlayer");
    var playButton = document.getElementById("playButton");

    if (video.paused) {
        video.play();
        playButton.style.display = "none"; // Hide play button
    }
}

// $(document).ready(function(){
    
// });
document.addEventListener("DOMContentLoaded", function () {
    new Swiper(".mySwiper", {
        spaceBetween: 20,
        loop: true,
        autoplay: {
            delay: 2000, // Auto slide every 2 seconds
            disableOnInteraction: false,
        },
        pagination: {
            el: ".swiper-pagination",
            clickable: true,
        },
        // navigation: {
        //     nextEl: ".swiper-button-next",
        //     prevEl: ".swiper-button-prev",
        // },
        breakpoints: {
            1024: { slidesPerView: 8 },
            768: { slidesPerView: 5, spaceBetween:10 },
            480: { slidesPerView: 3 },
            0:{ slidesPerView: 2 }
        }
    });
    new Swiper(".sponsorSwiper", {
        spaceBetween: 20,
        loop: true,
        autoplay: {
            delay: 2000, // Auto slide every 2 seconds
            disableOnInteraction: false,
        },
        breakpoints: {
            1024: { slidesPerView: 6 },
            768: { slidesPerView: 4 },
            480: { slidesPerView: 2 },
            0:{ slidesPerView: 2 }
        }
    });
    new Swiper(".ourClientsSwiper", {
        spaceBetween: 20,
        loop: true,
        responsive: true,
        autoplay: {
            delay: 3000, // Auto slide every 3 seconds
            disableOnInteraction: false,
        },
        pagination: {
            el: ".swiper-pagination",
            clickable: true,
        },
        breakpoints: {
            1024: { slidesPerView: 3 },
            768: { slidesPerView: 2 },
            480: { slidesPerView: 1 },
            0:{ slidesPerView: 1 }
        }
    });
    const categoryLinks = document.querySelectorAll(".nav-tabs .nav-link");
    const blogItems = document.querySelectorAll(".blog-item");

    categoryLinks.forEach(link => {
        link.addEventListener("click", function (e) {
            e.preventDefault();
            categoryLinks.forEach(link => link.classList.remove("active"));
            this.classList.add("active");

            let category = this.getAttribute("data-category");

            blogItems.forEach(item => {
                if (category === "all" || item.getAttribute("data-category") === category) {
                    item.style.display = "block";
                } else {
                    item.style.display = "none";
                }
            });
        });
    });
});
setTimeout(function () {
    var myModal = new bootstrap.Modal(document.getElementById('autoPopupModal'));
    myModal.show();
}, 6000);
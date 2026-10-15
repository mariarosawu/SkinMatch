/* ==========================================================
   SkinMatch
   app.js
   Author : Maria Rosa Wahyuning Utami
========================================================== */


/*==========================================================
    NAVBAR SCROLL EFFECT
==========================================================*/

const header = document.querySelector("header");

window.addEventListener("scroll", () => {

    if(window.scrollY > 40){

        header.classList.add("scrolled");

    }else{

        header.classList.remove("scrolled");

    }

});


/*==========================================================
    HAMBURGER MENU TOGGLE
==========================================================*/

const navToggle = document.getElementById("navToggle");
const navMenu   = document.getElementById("navMenu");

if(navToggle && navMenu){

    navToggle.addEventListener("click", () => {

        navToggle.classList.toggle("open");
        navMenu.classList.toggle("open");

    });

    // Close menu when a link is clicked
    navMenu.querySelectorAll("a").forEach(link => {

        link.addEventListener("click", () => {

            navToggle.classList.remove("open");
            navMenu.classList.remove("open");

        });

    });

    // Close menu when clicking outside
    document.addEventListener("click", (e) => {

        if(!navToggle.contains(e.target) && !navMenu.contains(e.target)){

            navToggle.classList.remove("open");
            navMenu.classList.remove("open");

        }

    });

}


/*==========================================================
    FADE ANIMATION (INTERSECTION OBSERVER)
==========================================================*/

const observer = new IntersectionObserver((entries) => {

    entries.forEach(entry => {

        if(entry.isIntersecting){

            entry.target.classList.add("show");

        }

    });

},{
    threshold:0.15
});

document.querySelectorAll(".fade").forEach(el => {

    observer.observe(el);

});


/*==========================================================
    SKIN CARD ACTIVE
==========================================================*/

const cards = document.querySelectorAll(".skin-card");

cards.forEach(card => {

    card.addEventListener("click",() => {

        cards.forEach(item => {

            item.classList.remove("active");

        });

        card.classList.add("active");

    });

});


/*==========================================================
    SMOOTH BUTTON RIPPLE
==========================================================*/

const buttons = document.querySelectorAll(".btn");

buttons.forEach(btn => {

    btn.addEventListener("click", function(e){

        const circle = document.createElement("span");

        const diameter = Math.max(this.clientWidth, this.clientHeight);

        const radius = diameter / 2;

        circle.style.width = circle.style.height = `${diameter}px`;

        circle.style.left = `${e.clientX - this.getBoundingClientRect().left - radius}px`;

        circle.style.top = `${e.clientY - this.getBoundingClientRect().top - radius}px`;

        circle.classList.add("ripple");

        const existing = this.getElementsByClassName("ripple")[0];

        if(existing){

            existing.remove();

        }

        this.appendChild(circle);

    });

});


/*==========================================================
    LOADING SCREEN
==========================================================*/

function showLoading(){

    const loading = document.getElementById("loading");

    if(loading){

        loading.style.display = "flex";

    }

}

function hideLoading(){

    const loading = document.getElementById("loading");

    if(loading){

        loading.style.display = "none";

    }

}


/*==========================================================
    FORM SUBMIT
==========================================================*/

const recommendationForm = document.getElementById("recommendationForm");

if(recommendationForm){

    recommendationForm.addEventListener("submit", () => {

        showLoading();

    });

}


/*==========================================================
    SCROLL TO TOP ON UNLOAD
==========================================================*/

window.addEventListener("beforeunload", () => {

    window.scrollTo(0, 0);

});


/*==========================================================
    CONSOLE
==========================================================*/

console.log("SkinMatch Ready");
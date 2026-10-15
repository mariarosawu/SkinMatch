/* ==========================================================
   SkinMatch
   Result Page Script
========================================================== */

document.addEventListener("DOMContentLoaded", () => {

    /* ==========================================
       Fade In Cards
    ========================================== */

    const cards = document.querySelectorAll(".product-card");

    cards.forEach((card, index) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(40px)";

        setTimeout(() => {

            card.style.transition = "all .7s ease";
            card.style.opacity = "1";
            card.style.transform = "translateY(0)";

        }, 200 + (index * 180));

    });


    /* ==========================================
       Hero Fade
    ========================================== */

    const hero = document.querySelector(".result-hero");

    if(hero){

        hero.style.opacity = "0";
        hero.style.transform = "translateY(20px)";

        setTimeout(() => {

            hero.style.transition = ".8s ease";
            hero.style.opacity = "1";
            hero.style.transform = "translateY(0)";

        },100);

    }


    /* ==========================================
       Profile Card Animation
    ========================================== */

    const profile = document.querySelector(".profile-card");

    if(profile){

        profile.style.opacity = "0";
        profile.style.transform = "translateY(25px)";

        setTimeout(() => {

            profile.style.transition = ".8s ease";
            profile.style.opacity = "1";
            profile.style.transform = "translateY(0)";

        },250);

    }


    /* ==========================================
       Hover Tilt Effect
    ========================================== */

    cards.forEach(card=>{

        card.addEventListener("mousemove",(e)=>{

            const rect = card.getBoundingClientRect();

            const x = e.clientX - rect.left;

            const y = e.clientY - rect.top;

            const rotateX = -(y - rect.height/2)/20;

            const rotateY = (x - rect.width/2)/20;

            card.style.transform = `
                perspective(900px)
                rotateX(${rotateX}deg)
                rotateY(${rotateY}deg)
                translateY(-8px)
            `;

        });

        card.addEventListener("mouseleave",()=>{

            card.style.transform = "";

        });

    });


    /* ==========================================
       Ingredient Hover
    ========================================== */

    document.querySelectorAll(".ingredient").forEach(tag=>{

        tag.addEventListener("mouseenter",()=>{

            tag.style.transform="translateY(-3px) scale(1.05)";

        });

        tag.addEventListener("mouseleave",()=>{

            tag.style.transform="";

        });

    });


    /* ==========================================
       Button Ripple
    ========================================== */

    const button = document.querySelector(".btn-recommend");

    if(button){

        button.addEventListener("click",function(e){

            const ripple = document.createElement("span");

            ripple.classList.add("ripple");

            const rect = this.getBoundingClientRect();

            ripple.style.left = `${e.clientX - rect.left}px`;
            ripple.style.top = `${e.clientY - rect.top}px`;

            this.appendChild(ripple);

            setTimeout(()=>{

                ripple.remove();

            },600);

        });

    }


    /* ==========================================
       Scroll Reveal
    ========================================== */

    const reveal = () => {

        document.querySelectorAll(".product-card").forEach(card=>{

            const windowHeight = window.innerHeight;

            const revealTop = card.getBoundingClientRect().top;

            if(revealTop < windowHeight - 80){

                card.classList.add("show");

            }

        });

    };

    reveal();

    window.addEventListener("scroll", reveal);

});
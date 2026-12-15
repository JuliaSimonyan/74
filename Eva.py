
import streamlit as st

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+Armenian:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Noto Serif Armenian', Georgia, serif;
}

.stApp {
    background: #eaf8fc;
    color: #252a35;
}

[data-testid="stHeader"],
[data-testid="stToolbar"] {
    display: none;
}


/* MINIMAL FOOTER */

.site-footer {
    width: 100%;
    margin-top: 80px;
    padding: 30px 7% 20px;
    background: #ffffff;
    border-top: 1px solid #dcecf3;
    box-sizing: border-box;
}

.footer-content {
    max-width: 1200px;
    margin: auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
}

.footer-brand {
    color: #173b5e;
    font-size: 19px;
    font-weight: 700;
    margin: 0;
}

.footer-description {
    color: #718096;
    font-size: 13px;
    margin-top: 7px;
}

.footer-links {
    display: flex;
    gap: 25px;
    flex-wrap: wrap;
}

.footer-links a {
    color: #526477;
    font-size: 14px;
    text-decoration: none;
    transition: color 0.3s ease;
}

.footer-links a:hover {
    color: #2463a6;
}

.footer-bottom {
    max-width: 1200px;
    margin: 25px auto 0;
    padding-top: 15px;
    border-top: 1px solid #edf2f5;
    text-align: center;
    color: #8995a3;
    font-size: 12px;
}

@media (max-width: 650px) {
    .footer-content {
        flex-direction: column;
        text-align: center;
    }

    .footer-links {
        justify-content: center;
        gap: 15px;
    }
}


.block-container {
    max-width: 100% !important;
    padding: 0 !important;
    margin: 0 !important;
}

/* HERO SECTION */

.hero {
    box-sizing: border-box;
    width: 95.9%;
    min-height: 520px;
    margin: 35px auto 30px;
    padding: 45px 4%;
    border-radius: 24px;
    background: linear-gradient(120deg, #d5e6f5, #c5e4ed);
    display: grid;
    grid-template-columns: 1.1fr 1fr;
    gap: 4%;
    align-items: center;
    box-shadow: 0 12px 35px rgba(50, 90, 120, 0.08);
}

.hero-copy {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}

.hero h1 {
    color: #172c43;
    font-size: clamp(32px, 3.3vw, 55px);
    font-weight: 800;
    line-height: 1.4;
    margin: 0 0 35px 0;
}

.hero p {
    color: #35485c;
    font-size: clamp(19px, 1.7vw, 27px);
    line-height: 1.8;
    margin: 0;
}

.hero-button {
    display: inline-block;
    margin-top: 38px;
    padding: 16px 25px;
    color: white !important;
    background: #2463a6;
    border-radius: 13px;
    text-decoration: none !important;
    font-size: 17px;
    font-weight: 700;
    transition: all 0.3s ease;
    box-shadow: 0 6px 16px rgba(36, 99, 166, 0.2);
}

.hero-button:hover {
    background: #174b83;
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(36, 99, 166, 0.3);
}

.hero-photo {
    width: 100%;
    height: 400px;
    object-fit: cover;
    border-radius: 20px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.12);
}

/* SUBJECT SECTION */

.subject-section {
    width: 90%;
    max-width: 1250px;
    margin: 75px auto;
}

.section-heading {
    color: #173b5e;
    font-size: clamp(25px, 2.5vw, 37px);
    font-weight: 800;
    text-align: center;
    margin-bottom: 30px;
}

.subject-copy {
    font-size: 18px;
    line-height: 2;
    color: #455365;
    text-align: justify;
    margin: 0 auto 45px;
}

/* SUBJECT CARDS */

.subject-card {
    background: #ffffff;
    border-radius: 22px;
    padding: 25px;
    margin: 35px auto;
    display: grid;
    grid-template-columns: 0.9fr 1.1fr;
    align-items: center;
    gap: 30px;
    box-shadow: 0 8px 30px rgba(32, 73, 100, 0.09);
    border: 1px solid #dcecf3;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.subject-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 14px 35px rgba(32, 73, 100, 0.15);
}

.subject-card img {
    width: 100%;
    height: 280px;
    object-fit: cover;
    border-radius: 16px;
}

.subject-title {
    font-size: 24px;
    font-weight: 800;
    margin-bottom: 18px;
    color: #1e4b70;
    line-height: 1.6;
}

.subject-description {
    font-size: 16px;
    line-height: 1.9;
    color: #536171;
}

/* FOOTER */

.site-footer {
    background: #173b5e;
    color: white;
    padding: 30px 15px;
    text-align: center;
    margin-top: 70px;
    font-size: 15px;
}

/* RESPONSIVE */

@media (max-width: 850px) {
    .hero {
        grid-template-columns: 1fr;
        padding: 30px;
        min-height: auto;
        margin-top: 20px;
    }

    .hero-photo {
        height: 300px;
    }

    .subject-section {
        width: 92%;
    }

    .subject-card {
        grid-template-columns: 1fr;
    }

    .subject-card img {
        height: 250px;
    }
}

@media (max-width: 500px) {
    .hero {
        padding: 22px;
    }

    .hero h1 {
        font-size: 30px;
        margin-bottom: 20px;
    }

    .hero p {
        font-size: 17px;
    }

    .subject-copy {
        font-size: 16px;
        text-align: left;
    }

    .subject-card {
        padding: 17px;
    }

    .subject-title {
        font-size: 21px;
    }
}


/* TESTIMONIALS / USER OPINIONS */
.testimonials-section {
    width: 100%;
    padding: 58px 0 62px;
    margin: 65px auto 0;
    background: #eaf8fc;
    text-align: center;
}
.testimonials-heading {
    color: #252a35;
    font-size: clamp(25px, 2.5vw, 36px);
    font-weight: 700;
    margin: 0 auto 42px;
    padding: 0 18px;
}
.testimonial-slider {
    position: relative;
    width: min(78%, 1050px);
    min-height: 390px;
    margin: 0 auto;
    padding: 65px 90px 55px;
    box-sizing: border-box;
    background: #fff;
    border-radius: 15px;
    box-shadow: 0 8px 28px rgba(50, 90, 120, 0.05);
}
.testimonial-slide {
    display: none;
    max-width: 690px;
    min-height: 245px;
    margin: 0 auto;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}
#testimonial-1:checked ~ .testimonial-slides .slide-1,
#testimonial-2:checked ~ .testimonial-slides .slide-2,
#testimonial-3:checked ~ .testimonial-slides .slide-3 {
    display: flex;
}
.testimonial-quote {
    color: #30323a;
    font-size: clamp(16px, 1.45vw, 20px);
    line-height: 1.9;
    margin: 0 0 30px;
}
.testimonial-author {
    color: #566171;
    font-size: 14px;
    font-weight: 600;
}
.testimonial-controls {
    position: absolute;
    inset: 0;
    pointer-events: none;
}
.testimonial-arrow {
    position: absolute;
    top: 46%;
    color: #111;
    font-size: 38px;
    line-height: 1;
    cursor: pointer;
    pointer-events: auto;
    user-select: none;
    padding: 10px;
}
.testimonial-controls .testimonial-arrow { display: none; }
#testimonial-1:checked ~ .testimonial-controls .prev-1,
#testimonial-1:checked ~ .testimonial-controls .next-1,
#testimonial-2:checked ~ .testimonial-controls .prev-2,
#testimonial-2:checked ~ .testimonial-controls .next-2,
#testimonial-3:checked ~ .testimonial-controls .prev-3,
#testimonial-3:checked ~ .testimonial-controls .next-3 {
    display: block;
}
.testimonial-arrow:hover { color: #2463a6; }
.arrow-left { left: 28px; }
.arrow-right { right: 28px; }
.testimonial-dots {
    position: absolute;
    bottom: 37px;
    left: 0;
    right: 0;
    display: flex;
    justify-content: center;
    gap: 13px;
}
.testimonial-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #b7c1c9;
    cursor: pointer;
}
#testimonial-1:checked ~ .testimonial-dots label[for="testimonial-1"],
#testimonial-2:checked ~ .testimonial-dots label[for="testimonial-2"],
#testimonial-3:checked ~ .testimonial-dots label[for="testimonial-3"] {
    background: #252a35;
    transform: scale(1.2);
}
.testimonial-radio {
    position: absolute;
    opacity: 0;
    pointer-events: none;
}

/* EXPANDED FOOTER */
.site-footer {
    margin-top: 0;
    padding: 48px 7% 22px;
    text-align: left;
}
.footer-content {
    max-width: 1250px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1.5fr 1fr;
    gap: 35px;
    align-items: start;
}
.footer-brand {
    font-size: 24px;
    font-weight: 800;
    margin: 0 0 12px;
}
.footer-description {
    max-width: 520px;
    color: #dce8f2;
    font-size: 15px;
    line-height: 1.9;
    margin: 0;
}
.footer-links-title {
    font-size: 17px;
    font-weight: 700;
    margin: 0 0 13px;
}
.footer-links {
    display: flex;
    flex-direction: column;
    gap: 10px;
}
.footer-links a {
    color: #dce8f2;
    text-decoration: none;
    font-size: 15px;
    width: fit-content;
}
.footer-links a:hover { color: #fff; text-decoration: underline; }
.footer-bottom {
    max-width: 1250px;
    margin: 32px auto 0;
    padding-top: 18px;
    border-top: 1px solid rgba(255,255,255,.22);
    color: #dce8f2;
    text-align: center;
    font-size: 13px;
}
@media (max-width: 700px) {
    .testimonial-slider {
        width: 92%;
        min-height: 420px;
        padding: 45px 48px 65px;
    }
    .testimonial-slide { min-height: 290px; }
    .arrow-left { left: 4px; }
    .arrow-right { right: 4px; }
    .testimonial-arrow { font-size: 30px; }
    .testimonial-dots { bottom: 25px; }
    .footer-content { grid-template-columns: 1fr; gap: 28px; }
    .site-footer { padding: 38px 7% 20px; }
}

</style>

<!-- HERO SECTION -->

<section class="hero" id="home">

    <div class="hero-copy">

        <h1>Մտածի՛ր լայն, սովորի՛ր անսահման</h1>

        <p>
            Կայքը քեզ հնարավորություն կտա
            քո գիտելիքներով և փորձով կիսվելու
            քո տարիքակիցների հետ
        </p>

        <a class="hero-button" href="?page=reg">
            Բացել Զրուցարանը →
        </a>

    </div>

    <img
        class="hero-photo"
        src="https://static.wixstatic.com/media/9053e3_f131ce4e057e45ee860fdaf0058648c2~mv2.jpg/v1/fill/w_1199,h_618,al_c,q_85,enc_avif,quality_auto/75c9f32ad6eafa2cc1424521464a7615.jpg"
        alt="Շրջանավարտներ"
    >

</section>

<!-- SUBJECT SECTION -->

<section class="subject-section" id="subjects">

    <h2 class="section-heading">
        Հոսքային առարկաները և դրանց կարևորությունը
    </h2>

    <div class="subject-copy">

        <p>
        Հոսքային առարկաները կրթական համակարգի կարևոր մասն են կազմում։
        Դրանք հնարավորություն են տալիս աշակերտներին ավելի խորությամբ
        ուսումնասիրելու իրենց նախընտրած առարկաները, զարգացնելու
        գիտելիքները և բացահայտելու սեփական հետաքրքրություններն ու
        կարողությունները։ Յուրաքանչյուր աշակերտ ունի իր նախասիրությունները,
        նպատակներն ու երազանքները, և հենց հոսքային ուսուցումն է օգնում
        ճիշտ ընտրություն կատարել ու մոտենալ դրանց իրականացմանը։
        Հոսքային առարկաների շնորհիվ սովորողները կարողանում են
        կենտրոնանալ իրենց ապագա մասնագիտությանն առավել համապատասխան
        գիտելիքների վրա։ Դրանք զարգացնում են ոչ միայն աշակերտների
        մտածողությունը, այլև վերլուծելու, ստեղծագործելու, ինքնուրույն
        որոշումներ կայացնելու և տարբեր խնդիրներ լուծելու հմտությունները։
        </p>

    </div>

    <!-- MATHEMATICS -->

    <div class="subject-card">

        <img
            src="https://static.wixstatic.com/media/9053e3_9d483ff787cc498aba8f7a60ead374a8~mv2.gif"
            alt="Մաթեմատիկա"
        >

        <div>

            <div class="subject-title">
                Մաթեմատիկան՝ որպես հոսքային առարկա
            </div>

            <div class="subject-description">

                Մաթեմատիկան խորացված ծրագրով ուսումնասիրվում է
                ֆիզմաթ և տնտեսագիտական հոսքերում։

                Այն ընդգրկում է հանրահաշիվ, մաթեմատիկական անալիզ,
                եռանկյունաչափություն և երկրաչափություն։

                Առարկան զարգացնում է տրամաբանական մտածողությունը
                և կարևոր հիմք է ինժեներական, ՏՏ, ֆինանսական ու
                տնտեսագիտական մասնագիտությունների համար։

            </div>

        </div>

    </div>

    <!-- PHYSICS -->

    <div class="subject-card">

        <img
            src="https://static.wixstatic.com/media/9053e3_bf21723e309d431cb20d5d64b17364e4~mv2.gif"
            alt="Ֆիզիկա"
        >

        <div>

            <div class="subject-title">
                Ֆիզիկան՝ որպես հոսքային առարկա
            </div>

            <div class="subject-description">

                Ֆիզիկան ուսուցանվում է խորացված ծրագրով՝
                հիմնականում ֆիզմաթ և բնագիտական հոսքերում։

                Այն ներառում է մեխանիկա, էլեկտրադինամիկա,
                օպտիկա և քվանտային ֆիզիկայի հիմունքներ,
                ինչպես նաև բարդ խնդիրների լուծում և
                լաբորատոր աշխատանքներ։

                Առարկան նախապատրաստում է աշակերտներին
                ինժեներական, ՏՏ, ճարտարապետական և
                բնագիտական մասնագիտություններին։

            </div>

        </div>

    </div>

        <div class="subject-card">

        <img
            src="https://static.wixstatic.com/media/9053e3_0a721f6019f947fe8d64682ab496a938~mv2.gif"
            alt="Պատմություն"
        >

        <div>

            <div class="subject-title">
               Պատմությունը (Հայոց և Համաշխարհային)՝ որպես հոսքային առարկա, խորացված ծրագրով ուսուցանվում է հումանիտար և հասարակագիտական հոսքերում:
            </div>

            <div class="subject-description">

               Այն ընդգրկում է պատմական իրադարձությունների, փաստաթղթերի ու քաղաքական գործընթացների խորը վերլուծություն՝ հին շրջանից մինչև նորագույն ժամանակներ: Առարկան զարգացնում է քննադատական մտածողությունը և հանդիսանում է հիմնարար բազա իրավագիտության, միջազգային հարաբերությունների, քաղաքագիտության և պատմագիտության համար:

            </div>

        </div>

    </div>
     <div class="subject-card">
    
            <img
                src="https://static.wixstatic.com/media/9053e3_d5fc3896bceb4644b3b5e3054ef67a48~mv2.gif"
                alt="Աշխարհագրություն"
            >
    
            <div>
    
                <div class="subject-title">
Աշխարհագրությունը՝ որպես հոսքային առարկա, խորացված ծրագրով ուսուցանվում է բնագիտական և տնտեսագիտական հոսքերում:                </div>
    
                <div class="subject-description">
    

Այն ընդգրկում է ֆիզիկական, սոցիալ-տնտեսական և քաղաքական աշխարհագրության խորը ուսումնասիրություն, քարտեզագրական վերլուծություններ և բնական ռեսուրսների գնահատում: Առարկան հանդիսանում է հիմնարար բազա զբոսաշրջության (տուրիզմ), տնտեսագիտության, միջազգային հարաբերությունների, բնապահպանության և երկրաբանության համար:    
                </div>
    
            </div>
    
        </div>
<div class="subject-card">
    
            <img
                src="https://static.wixstatic.com/media/9053e3_959b1decedac458db2f2751c52a45bef~mv2.gif"
                alt="Կենսաբանություն"
            >
    
            <div>
    
                <div class="subject-title">
        Կենսաբանությունը՝ որպես հոսքային առարկա, խորացված ծրագրով ուսուցանվում է բնագիտական և քիմիակենսաբանական հոսքերում:
    
                <div class="subject-description">
    

Այն ընդգրկում է բջջաբանության, գենետիկայի, էվոլյուցիոն տեսության, մարդու անատոմիայի և էկոլոգիայի խորը ուսումնասիրություն՝ զուգորդված լաբորատոր աշխատանքներով: Առարկան հանդիսանում է հիմնարար բազա բժշկության, դեղագիտության, կենսատեխնոլոգիաների, հոգեբանության և գյուղատնտեսության համար:                </div>
    
            </div>
    
        </div>

</section>

<!-- FOOTER -->


<!-- TESTIMONIALS SECTION -->
<section class="testimonials-section" id="opinions">
    <h2 class="testimonials-heading">Մեր օգտատերերի կարծիքները</h2>

    <div class="testimonial-slider">
        <input class="testimonial-radio" type="radio" name="testimonial"
               id="testimonial-1" checked>
        <input class="testimonial-radio" type="radio" name="testimonial"
               id="testimonial-2">
        <input class="testimonial-radio" type="radio" name="testimonial"
               id="testimonial-3">

        <div class="testimonial-slides">
            <article class="testimonial-slide slide-1">
                <p class="testimonial-quote">
                    «Այս կայքն ինձ շատ օգնեց ավելի լավ ճանաչելու
                    իմ հետաքրքրությունները և բացահայտելու նոր հնարավորություններ։
                    Այստեղ սովորելը դարձավ ավելի հետաքրքիր ու հասանելի»։
                </p>
                <p class="testimonial-author">Անի — աշակերտուհի</p>
            </article>

            <article class="testimonial-slide slide-2">
                <p class="testimonial-quote">
                    «Կայքի միջոցով կարողացա ավելի խորությամբ ուսումնասիրել
                    ինձ հետաքրքրող առարկաները և կիսվել գիտելիքներով
                    ընկերներիս հետ»։
                </p>
                <p class="testimonial-author">Դավիթ — աշակերտ</p>
            </article>

            <article class="testimonial-slide slide-3">
                <p class="testimonial-quote">
                    «Ինձ հատկապես դուր է գալիս, որ այստեղ կարելի է
                    գտնել օգտակար տեղեկություններ, նոր գաղափարներ
                    և մոտիվացիա՝ շարունակելու սովորել»։
                </p>
                <p class="testimonial-author">Մարիամ — աշակերտուհի</p>
            </article>
        </div>

        <div class="testimonial-controls">
            <label class="testimonial-arrow arrow-left prev-1" for="testimonial-3">‹</label>
            <label class="testimonial-arrow arrow-right next-1" for="testimonial-2">›</label>
            <label class="testimonial-arrow arrow-left prev-2" for="testimonial-1">‹</label>
            <label class="testimonial-arrow arrow-right next-2" for="testimonial-3">›</label>
            <label class="testimonial-arrow arrow-left prev-3" for="testimonial-2">‹</label>
            <label class="testimonial-arrow arrow-right next-3" for="testimonial-1">›</label>
        </div>

        <div class="testimonial-dots">
            <label class="testimonial-dot" for="testimonial-1" aria-label="Կարծիք 1"></label>
            <label class="testimonial-dot" for="testimonial-2" aria-label="Կարծիք 2"></label>
            <label class="testimonial-dot" for="testimonial-3" aria-label="Կարծիք 3"></label>
        </div>
    </div>
</section>

<footer class="site-footer">
    <div class="footer-content">
        <div>
            <h3 class="footer-brand">Սովորիր անսահման</h3>
            <p class="footer-description">
                Կրթությունը նոր հնարավորությունների ճանապարհ է։
                Բացահայտի՛ր հետաքրքրություններդ, զարգացրո՛ւ գիտելիքներդ
                և կիսի՛ր դրանք ուրիշների հետ։
            </p>
        </div>

        <div>
            <h4 class="footer-links-title">Բաժիններ</h4>
            <nav class="footer-links" aria-label="Footer navigation">
                <a href="#home">Գլխավոր</a>
                <a href="#subjects">Հոսքային առարկաներ</a>
                <a href="#opinions">Օգտատերերի կարծիքներ</a>
            </nav>
        </div>
    </div>

    <div class="footer-bottom">
        © 2026 Սովորիր անսահման | Բոլոր իրավունքները պաշտպանված են
    </div>
</footer>
""")

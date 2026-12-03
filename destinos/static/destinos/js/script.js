const header = document.querySelector('header');

window.addEventListener('scroll', function(){
    header.classList.toggle('sticky', window.scrollY > 60);
});

const imagenes = [
    '/static/destinos/img/londres1.jpg',
    '/static/destinos/img/tour1.jpg',
    '/static/destinos/img/londres2.jpg',
    '/static/destinos/img/tour2.jpg'
];

const heroSection = document.querySelector('.hero');
const intervalo = 5000;
let indiceImagen = 0;

function cambiarImagen(){
    heroSection.style.backgroundImage = `linear-gradient(to left, 
rgba(128, 0, 128, 0.7),
rgba(147, 112, 219, 0.7),
rgba(67, 183, 184, 0.7)), url("${imagenes[indiceImagen]}")`;
    indiceImagen = (indiceImagen + 1) % imagenes.length;
}

cambiarImagen();
setInterval(cambiarImagen, intervalo);

let menu = document.querySelector('#menu-icon');
let navbar = document.querySelector('.menu');
let enlaces = document.querySelectorAll('.menu a');

menu.onclick = () => {
    navbar.classList.toggle('open');
    menu.classList.toggle('bx-x');
};

enlaces.forEach(link => {
    link.onclick = () => {
        navbar.classList.remove('open');
        menu.classList.remove('bx-x');
    };
});

var typed = new Typed('#typed', {
    strings: [
        '<i> PLANIFICA TU PRÓXIMO VIAJE IDEAL </i>',
        'DESCUBRE DESTINOS MARAVILLOSOS',
        'EMPIEZA A PLANIFICAR AHORA'
    ],
    typeSpeed: 50,
    backSpeed: 50,
    loop: true,
    cursorChar: ""
});

const swiper = new Swiper('.swiper', {
    direction: 'horizontal',
    loop: true,
    pagination: {
        el: '.swiper-pagination',
    },
    navigation: {
        nextEl: '.swiper-button-next',
        prevEl: '.swiper-button-prev',
    },
    scrollbar: {
        el: '.swiper-scrollbar',
    },
});

const formContacto = document.getElementById('form-contacto');

if (formContacto) {
    formContacto.addEventListener('submit', function(e) {
        e.preventDefault();

        const inputNombre = document.getElementById('nombre');
        const inputEmail = document.getElementById('email');
        const inputMensaje = document.getElementById('mensaje');

        const errorNombre = document.getElementById('error-nombre');
        const errorEmail = document.getElementById('error-email');
        const errorMensaje = document.getElementById('error-mensaje');

        limpiarErrores();

        let esValido = true;
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (inputNombre.value.trim() === '') {
            mostrarError(inputNombre, errorNombre, 'Por favor, ingresa tu nombre.');
            esValido = false;
        }

        if (inputEmail.value.trim() === '') {
            mostrarError(inputEmail, errorEmail, 'Por favor, ingresa tu correo.');
            esValido = false;
        } else if (!emailRegex.test(inputEmail.value.trim())) {
            mostrarError(inputEmail, errorEmail, 'Ingresa un correo electrónico válido.');
            esValido = false;
        }

        if (inputMensaje.value.trim() === '') {
            mostrarError(inputMensaje, errorMensaje, 'Por favor, escribe un mensaje.');
            esValido = false;
        }

        if (esValido) {
            alert('¡Mensaje enviado con éxito!');
            formContacto.reset();
            limpiarErrores();
        }
    });
}

function mostrarError(input, spanError, mensaje) {
    spanError.textContent = mensaje;
    input.classList.add('input-error');
}

function limpiarErrores() {
    const mensajesError = document.querySelectorAll('.error-msg');
    const inputs = document.querySelectorAll('#form-contacto input, #form-contacto textarea');

    mensajesError.forEach(span => span.textContent = '');
    inputs.forEach(input => input.classList.remove('input-error'));
}
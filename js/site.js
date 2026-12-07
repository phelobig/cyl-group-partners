/* =========================================================
   CYL Group Partners — Interactions
   ========================================================= */

(function () {
  "use strict";

  var WHATSAPP = "22674900515";
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Header ---------- */
  var header = document.querySelector(".site-header");
  var progress = document.querySelector("[data-progress]");

  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle("is-scrolled", y > 16);
    if (progress) {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var ratio = max > 0 ? Math.min(y / max, 1) : 0;
      progress.style.transform = "scaleX(" + ratio + ")";
    }
  }

  var ticking = false;
  window.addEventListener(
    "scroll",
    function () {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(function () {
          onScroll();
          ticking = false;
        });
      }
    },
    { passive: true }
  );
  onScroll();

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector("[data-menu-toggle]");
  var menu = document.getElementById("mobile-menu");

  function setMenu(open) {
    if (!toggle || !menu) return;
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", open ? "false" : "true");
    document.body.classList.toggle("menu-open", open);
    if (open) {
      window.setTimeout(function () {
        var first = menu.querySelector("a, button");
        if (first) first.focus();
      }, 80);
    } else {
      toggle.focus();
    }
  }

  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });

    menu.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && menu.classList.contains("is-open")) {
        setMenu(false);
      }
      if (event.key !== "Tab" || !menu.classList.contains("is-open")) return;
      var focusables = [toggle].concat(
        Array.prototype.slice.call(menu.querySelectorAll("a, button"))
      );
      var first = focusables[0];
      var last = focusables[focusables.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 900 && menu.classList.contains("is-open")) {
        setMenu(false);
      }
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));

  if (revealItems.length) {
    if ("IntersectionObserver" in window && !reducedMotion) {
      var revealObserver = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              revealObserver.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -6% 0px", threshold: 0.06 }
      );
      revealItems.forEach(function (item) {
        revealObserver.observe(item);
      });
    } else {
      revealItems.forEach(function (item) {
        item.classList.add("is-visible");
      });
    }
  }

  /* ---------- Lightbox ---------- */
  var lightbox = document.getElementById("lightbox");
  if (lightbox) {
    var lightboxImg = lightbox.querySelector(".lightbox__img");
    var lightboxCaption = lightbox.querySelector(".lightbox__caption");
    var items = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
    var current = 0;

    function preload(index) {
      if (!items.length) return;
      var item = items[(index + items.length) % items.length];
      if (!item) return;
      var img = new Image();
      img.src = item.getAttribute("data-full");
    }

    function show(index) {
      if (!items.length) return;
      current = (index + items.length) % items.length;
      var item = items[current];
      var full = item.getAttribute("data-full");
      var caption = item.getAttribute("data-caption") || "";
      var alt = item.querySelector("img");
      lightboxImg.src = full;
      lightboxImg.alt = alt ? alt.alt : caption;
      lightboxCaption.textContent = caption;
      preload(current + 1);
    }

    items.forEach(function (item, index) {
      item.addEventListener("click", function (event) {
        event.preventDefault();
        show(index);
        if (typeof lightbox.showModal === "function") {
          lightbox.showModal();
        } else {
          lightbox.setAttribute("open", "");
        }
        var close = lightbox.querySelector("[data-lightbox-close]");
        if (close) close.focus();
      });
    });

    var closeBtn = lightbox.querySelector("[data-lightbox-close]");
    var prevBtn = lightbox.querySelector("[data-lightbox-prev]");
    var nextBtn = lightbox.querySelector("[data-lightbox-next]");

    if (closeBtn) closeBtn.addEventListener("click", function () { lightbox.close(); });
    if (prevBtn) prevBtn.addEventListener("click", function () { show(current - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function () { show(current + 1); });

    lightbox.addEventListener("click", function (event) {
      if (event.target === lightbox) lightbox.close();
    });

    lightbox.addEventListener("keydown", function (event) {
      if (event.key === "ArrowRight") {
        event.preventDefault();
        show(current + 1);
      } else if (event.key === "ArrowLeft") {
        event.preventDefault();
        show(current - 1);
      }
    });
  }

  /* ---------- Copy phone ---------- */
  Array.prototype.slice.call(document.querySelectorAll("[data-copy]")).forEach(function (button) {
    button.addEventListener("click", function () {
      var value = button.getAttribute("data-copy");
      var original = button.getAttribute("data-label") || button.textContent;
      function done() {
        button.textContent = "Copié";
        window.setTimeout(function () {
          button.textContent = original;
        }, 1800);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(value).then(done).catch(function () {});
      } else {
        var temp = document.createElement("textarea");
        temp.value = value;
        document.body.appendChild(temp);
        temp.select();
        try { document.execCommand("copy"); done(); } catch (error) {}
        document.body.removeChild(temp);
      }
    });
  });

  /* ---------- Contact form → WhatsApp ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = form.querySelector("[data-form-status]");
    var fallback = form.querySelector("[data-form-fallback]");

    var validators = {
      name: function (value) {
        return value.trim().length >= 2 ? "" : "Merci d’indiquer votre nom.";
      },
      phone: function (value) {
        var digits = value.replace(/[^0-9]/g, "");
        return digits.length >= 8 ? "" : "Merci d’indiquer un numéro valide.";
      },
      email: function (value) {
        if (!value.trim()) return "";
        return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value.trim())
          ? ""
          : "Cette adresse email semble incomplète.";
      },
      message: function (value) {
        return value.trim().length >= 10 ? "" : "Quelques mots suffisent (10 caractères minimum).";
      }
    };

    function fieldError(field, message) {
      var holder = field.closest(".field");
      if (!holder) return;
      var error = holder.querySelector(".field__error");
      if (message) {
        field.setAttribute("aria-invalid", "true");
        if (error) error.textContent = message;
      } else {
        field.removeAttribute("aria-invalid");
        if (error) error.textContent = "";
      }
    }

    function validate() {
      var firstInvalid = null;
      Object.keys(validators).forEach(function (name) {
        var field = form.elements[name];
        if (!field) return;
        var message = validators[name](field.value);
        fieldError(field, message);
        if (message && !firstInvalid) firstInvalid = field;
      });
      return firstInvalid;
    }

    form.addEventListener("input", function (event) {
      var field = event.target;
      if (validators[field.name]) fieldError(field, "");
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var invalid = validate();
      if (invalid) {
        invalid.focus();
        if (status) {
          status.hidden = false;
          status.textContent = "Quelques informations sont à vérifier avant l’envoi.";
        }
        return;
      }

      var data = new FormData(form);
      var lines = [
        "Bonjour CYL Group Partners,",
        "",
        "Je souhaite échanger avec vous.",
        "",
        "Nom : " + (data.get("name") || ""),
        "Téléphone : " + (data.get("phone") || ""),
        "Email : " + (data.get("email") || "Non renseigné"),
        "Besoin : " + (data.get("service") || "À préciser"),
        "",
        data.get("message") || "",
        "",
        "— Message envoyé depuis le site cyl-group-partners."
      ];

      var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(lines.join("\n"));
      var win = window.open(url, "_blank", "noopener,noreferrer");

      if (status) {
        status.hidden = false;
        if (win) {
          status.textContent = "WhatsApp s’ouvre avec votre message. Il ne vous reste qu’à envoyer.";
        } else {
          status.textContent = "Votre navigateur a bloqué l’ouverture de WhatsApp. Utilisez le lien ci-dessous.";
        }
      }
      if (fallback) {
        fallback.href = url;
        fallback.hidden = false;
      }
    });
  }

  /* ---------- Year ---------- */
  Array.prototype.slice.call(document.querySelectorAll("[data-year]")).forEach(function (node) {
    node.textContent = new Date().getFullYear();
  });
})();

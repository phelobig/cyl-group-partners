/* =========================================================
   CYL Group Partners — Interactions
   ========================================================= */

(function () {
  "use strict";

  var WHATSAPP = "22674919515";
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

  /* ---------- Menu déroulant Expertises ---------- */
  Array.prototype.slice.call(document.querySelectorAll(".nav__item--menu")).forEach(function (item) {
    var trigger = item.querySelector(".nav__caret");
    if (!trigger) return;

    function close() {
      item.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
    }

    trigger.addEventListener("click", function (event) {
      event.preventDefault();
      var open = !item.classList.contains("is-open");
      item.classList.toggle("is-open", open);
      trigger.setAttribute("aria-expanded", open ? "true" : "false");
    });

    item.addEventListener("focusout", function (event) {
      if (!item.contains(event.relatedTarget)) close();
    });

    document.addEventListener("click", function (event) {
      if (!item.contains(event.target)) close();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") close();
    });
  });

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

  /* ---------- Diagnostic express ---------- */
  var survey = document.querySelector("[data-survey]");

  function surveyAnswers() {
    if (!survey) return [];
    return Array.prototype.slice.call(survey.querySelectorAll("[data-survey-q]")).map(function (set) {
      var checked = set.querySelector("input:checked");
      var legend = set.querySelector("legend");
      var question = legend ? legend.textContent.replace(/^\s*\d+\s*/, "").trim() : "";
      return {
        question: question,
        label: checked ? checked.getAttribute("data-label") || "" : "",
        value: checked ? Number(checked.value) : 0,
        answered: Boolean(checked)
      };
    });
  }

  function surveyDiagnostic() {
    if (!survey) return "";
    var answers = surveyAnswers();
    if (!answers.length || answers.some(function (item) { return !item.answered; })) return "";
    var total = answers.reduce(function (sum, item) { return sum + item.value; }, 0);
    var maximum = Number(survey.getAttribute("data-survey-max")) || 0;
    var band = null;
    Array.prototype.slice.call(survey.querySelectorAll("[data-survey-band]")).some(function (node) {
      if (total <= Number(node.getAttribute("data-max"))) {
        band = node;
        return true;
      }
      return false;
    });
    var scoreNode = survey.querySelector("[data-survey-score]");
    if (scoreNode) scoreNode.textContent = String(total);

    var result = survey.querySelector("[data-survey-result]");
    if (result) {
      Array.prototype.slice.call(result.querySelectorAll("[data-survey-band]")).forEach(function (node) {
        node.hidden = node !== band;
      });
      result.hidden = false;
    }

    var label = band ? band.querySelector(".survey__band-label") : null;
    var lines = [
      "Diagnostic express (" + total + "/" + maximum + ")",
      label ? "Résultat : " + label.textContent : ""
    ];
    answers.forEach(function (item) {
      lines.push("• " + item.question + " → " + item.label);
    });
    return lines.filter(Boolean).join("\n");
  }

  if (survey) {
    var surveyError = survey.querySelector("[data-survey-error]");
    var surveyResult = survey.querySelector("[data-survey-result]");

    survey.addEventListener("submit", function (event) {
      event.preventDefault();
      var answers = surveyAnswers();
      var complete = answers.length && answers.every(function (item) { return item.answered; });
      if (surveyError) surveyError.hidden = complete;
      if (!complete) {
        if (surveyResult) surveyResult.hidden = true;
        var firstMissing = survey.querySelector("[data-survey-q]:not(:has(input:checked))");
        if (firstMissing) {
          var firstInput = firstMissing.querySelector("input");
          if (firstInput) firstInput.focus();
        }
        return;
      }
      surveyDiagnostic();
      if (surveyResult) {
        surveyResult.scrollIntoView({ behavior: reducedMotion ? "auto" : "smooth", block: "center" });
      }
    });

    survey.addEventListener("reset", function () {
      if (surveyError) surveyError.hidden = true;
      if (surveyResult) surveyResult.hidden = true;
      Array.prototype.slice.call(survey.querySelectorAll("[data-survey-band]")).forEach(function (node) {
        node.hidden = true;
      });
    });

    var reportBtn = survey.querySelector("[data-survey-report]");
    if (reportBtn) {
      reportBtn.addEventListener("click", function () {
        var diagnostic = surveyDiagnostic();
        var target = document.querySelector("[data-service-form]");
        if (!diagnostic || !target) return;
        var hidden = target.querySelector('textarea[name="diagnostic"]');
        var chip = target.querySelector("[data-diagnostic-chip]");
        if (hidden) hidden.value = diagnostic;
        if (chip) chip.hidden = false;
        target.scrollIntoView({ behavior: reducedMotion ? "auto" : "smooth", block: "start" });
        var message = target.querySelector('textarea[name="message"]');
        if (message) window.setTimeout(function () { message.focus({ preventScroll: true }); }, reducedMotion ? 0 : 500);
      });
    }
  }

  /* ---------- Formulaire de commande → WhatsApp ---------- */
  var serviceForm = document.querySelector("[data-service-form]");
  if (serviceForm) {
    var orderStatus = serviceForm.querySelector("[data-form-status]");
    var orderFallback = serviceForm.querySelector("[data-form-fallback]");
    var clearDiag = serviceForm.querySelector("[data-diagnostic-clear]");
    var diagChip = serviceForm.querySelector("[data-diagnostic-chip]");
    var diagField = serviceForm.querySelector('textarea[name="diagnostic"]');

    function orderError(field, message) {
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

    function orderValidate() {
      var firstInvalid = null;
      Array.prototype.slice.call(serviceForm.querySelectorAll("input, select, textarea")).forEach(function (field) {
        if (field.type === "hidden" || field.name === "diagnostic" || field.name === "service") return;
        var value = (field.value || "").trim();
        var message = "";
        if (field.required && !value) {
          message = "Ce champ est nécessaire pour préparer votre demande.";
        } else if (value && field.name === "phone") {
          message = value.replace(/[^0-9]/g, "").length >= 8
            ? ""
            : "Merci d’indiquer un numéro valide.";
        } else if (value && field.type === "email") {
          message = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value)
            ? ""
            : "Cette adresse email semble incomplète.";
        } else if (value && field.name === "message" && value.length < 10) {
          message = "Quelques mots suffisent (10 caractères minimum).";
        } else if (value && field.type === "text" && value.length < 2) {
          message = "Merci de préciser cette information.";
        }
        orderError(field, message);
        if (message && !firstInvalid) firstInvalid = field;
      });
      return firstInvalid;
    }

    function fieldLabel(field) {
      var holder = field.closest(".field");
      var label = holder ? holder.querySelector("label") : null;
      return label ? label.textContent.replace(/\*/g, "").trim() : field.name;
    }

    serviceForm.addEventListener("input", function (event) {
      if (event.target.name !== "diagnostic") orderError(event.target, "");
    });

    if (clearDiag) {
      clearDiag.addEventListener("click", function () {
        if (diagField) diagField.value = "";
        if (diagChip) diagChip.hidden = true;
      });
    }

    serviceForm.addEventListener("submit", function (event) {
      event.preventDefault();
      var invalid = orderValidate();
      if (invalid) {
        invalid.focus();
        if (orderStatus) {
          orderStatus.hidden = false;
          orderStatus.textContent = "Quelques informations sont à vérifier avant de préparer votre demande.";
        }
        return;
      }

      var service = serviceForm.getAttribute("data-service") || "votre prestation";
      var lines = [
        "Bonjour CYL Group Partners,",
        "",
        "Je souhaite commander : " + service + ".",
        ""
      ];

      Array.prototype.slice.call(serviceForm.querySelectorAll(".field input, .field select, .field textarea")).forEach(function (field) {
        if (field.name === "message" || field.name === "diagnostic") return;
        var value = (field.value || "").trim();
        if (!value) return;
        lines.push(fieldLabel(field) + " : " + value);
      });

      var message = serviceForm.querySelector('textarea[name="message"]');
      if (message && message.value.trim()) {
        lines.push("", "Mon besoin :", message.value.trim());
      }

      if (diagField && diagField.value.trim()) {
        lines.push("", diagField.value.trim());
      }

      lines.push("", "— Demande préparée depuis le site cyl-group-partners.");
      var url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(lines.join("\n"));
      var win = window.open(url, "_blank", "noopener,noreferrer");

      if (orderStatus) {
        orderStatus.hidden = false;
        orderStatus.textContent = win
          ? "WhatsApp s’ouvre avec votre demande. Il ne vous reste qu’à l’envoyer."
          : "Votre navigateur a bloqué l’ouverture de WhatsApp. Utilisez le lien ci-dessous.";
      }
      if (orderFallback) {
        orderFallback.href = url;
        orderFallback.hidden = false;
      }
    });
  }

  /* ---------- Year ---------- */
  Array.prototype.slice.call(document.querySelectorAll("[data-year]")).forEach(function (node) {
    node.textContent = new Date().getFullYear();
  });
})();

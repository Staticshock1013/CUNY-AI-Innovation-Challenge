(function () {
  "use strict";

  const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute("content") || "";

  document.body.addEventListener("htmx:configRequest", function (event) {
    if (csrfToken) {
      event.detail.headers["X-CSRFToken"] = csrfToken;
    }
  });

  function toast(type, message) {
    const region = document.getElementById("toastRegion");
    if (!region) return;
    const el = document.createElement("div");
    el.className = `toast toast-${type || "info"}`;
    el.setAttribute("role", "status");
    el.innerHTML = `<span class="toast-icon">${type === "success" ? "✓" : type === "error" ? "!" : "i"}</span><span></span><button type="button" class="toast-close" aria-label="Dismiss">×</button>`;
    el.querySelector("span:nth-child(2)").textContent = message;
    region.appendChild(el);
    bindToast(el);
  }

  function bindToast(el) {
    const close = el.querySelector(".toast-close");
    if (close) close.addEventListener("click", () => el.remove());
    setTimeout(() => {
      if (el.isConnected) {
        el.style.opacity = "0";
        el.style.transform = "translateY(6px)";
        setTimeout(() => el.remove(), 220);
      }
    }, 5200);
  }

  document.querySelectorAll(".toast").forEach(bindToast);

  document.body.addEventListener("toast", function (event) {
    const detail = event.detail || {};
    toast(detail.type || "info", detail.message || "Done.");
  });

  document.body.addEventListener("htmx:responseError", function (event) {
    const status = event.detail.xhr?.status;
    if (status === 401) return;
    if (status === 403) {
      toast("error", "Only club officers can do that.");
    } else if (status === 422 || status === 400) {
      toast("error", "Please check the form and try again.");
    } else if (status >= 500) {
      toast("error", "Something went wrong. Please try again.");
    }
  });

  document.body.addEventListener("htmx:afterSwap", function (event) {
    const dialog = event.detail.target?.closest?.("dialog");
    if (dialog) dialog.close();
  });

  // Notification popover
  const bellButton = document.getElementById("notificationButton");
  const notificationPanel = document.getElementById("notificationPanel");
  if (bellButton && notificationPanel) {
    bellButton.addEventListener("click", function () {
      notificationPanel.classList.toggle("is-open");
    });
    document.addEventListener("click", function (event) {
      if (!notificationPanel.classList.contains("is-open")) return;
      if (notificationPanel.contains(event.target) || bellButton.contains(event.target)) return;
      notificationPanel.classList.remove("is-open");
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") notificationPanel.classList.remove("is-open");
    });
  }

  // Mobile sidebar
  const sidebar = document.getElementById("sidebar");
  const scrim = document.querySelector(".sidebar-scrim");
  function setSidebar(open) {
    if (!sidebar) return;
    sidebar.classList.toggle("is-open", open);
    scrim?.classList.toggle("is-open", open);
  }
  document.querySelectorAll("[data-sidebar-toggle]").forEach((button) => {
    button.addEventListener("click", () => setSidebar(true));
  });
  document.querySelectorAll("[data-sidebar-close]").forEach((button) => {
    button.addEventListener("click", () => setSidebar(false));
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setSidebar(false);
  });

  // Dialogs
  document.addEventListener("click", function (event) {
    const openButton = event.target.closest("[data-dialog-open]");
    if (openButton) {
      event.preventDefault();
      const dialog = document.getElementById(openButton.dataset.dialogOpen);
      if (dialog && typeof dialog.showModal === "function") dialog.showModal();
    }
    const closeButton = event.target.closest("[data-dialog-close]");
    if (closeButton) {
      closeButton.closest("dialog")?.close();
    }
    const dialog = event.target.closest("dialog");
    if (dialog && event.target === dialog) dialog.close();
  });

  // Destructive confirmations
  document.addEventListener("submit", function (event) {
    const form = event.target.closest("form[data-confirm]");
    if (form && !window.confirm(form.dataset.confirm)) {
      event.preventDefault();
    }
  });

  // Demo account fillers
  document.querySelectorAll("[data-fill-username]").forEach((button) => {
    button.addEventListener("click", function () {
      const username = document.querySelector('input[name="username"]');
      const password = document.querySelector('input[name="password"]');
      if (username) username.value = button.dataset.fillUsername || "";
      if (password) password.value = button.dataset.fillPassword || "";
      password?.focus();
    });
  });

  // Search shortcut
  document.addEventListener("keydown", function (event) {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
      const search = document.querySelector(".global-search input");
      if (search) {
        event.preventDefault();
        search.focus();
      }
    }
  });

  // Show chosen filename
  document.querySelectorAll('input[type="file"]').forEach((input) => {
    input.addEventListener("change", function () {
      const zone = input.closest(".dropzone");
      if (!zone) return;
      const title = zone.querySelector(".dropzone-title");
      if (title && input.files?.length) title.textContent = input.files[0].name;
    });
  });

  // Mark unread dots when notification panel is opened after loading.
  document.body.addEventListener("htmx:afterSwap", function (event) {
    if (event.detail.target?.id === "notificationPanel") {
      notificationPanel?.classList.add("is-open");
    }
  });
})();

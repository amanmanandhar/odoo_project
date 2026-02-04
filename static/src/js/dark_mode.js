/** @odoo-module **/

import { NavBar } from "@web/webclient/navbar/navbar";
import { patch } from "@web/core/utils/patch";
import { useState, onMounted } from "@odoo/owl";

document.addEventListener("DOMContentLoaded", () => {
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark-mode");
    }
});

patch(NavBar.prototype, {
    setup(...args) {
        const result = super.setup(...args);

        this.themeState = useState({
            dark: localStorage.getItem("theme") === "dark",
        });

        onMounted(() => {
            if (this.themeState.dark) {
                this.enableDarkMode();
            }
        });

        return result;
    },

    toggleTheme() {
        this.themeState.dark = !this.themeState.dark;
        this.themeState.dark ? this.enableDarkMode() : this.disableDarkMode();
    },

    enableDarkMode() {
        document.body.classList.add("dark-mode");
        localStorage.setItem("theme", "dark");
        this.themeState.dark = true;
    },

    disableDarkMode() {
        document.body.classList.remove("dark-mode");
        localStorage.setItem("theme", "light");
        this.themeState.dark = false;
    },
});

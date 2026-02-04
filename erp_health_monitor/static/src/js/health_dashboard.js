/** @odoo-module **/

import { Component, useState, onMounted, onWillUnmount } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

class HealthDashboard extends Component {
    setup(){
        this.orm = useService("orm");
        this.notification = useService("notification");

        this.state = useState({
            metrics: {
                cpu: 0,
                memory: 0,
                disk: 0,
                users: 0,
                failed_crons: 0
            },
            loading: true,
            error: null,
        });

        onMounted(() => {
            this.loadMetrics();
            this.interval = setInterval(() => this.loadMetrics(), 5000);
        });

        onWillUnmount(() => {
            if (this.interval) {
                clearInterval(this.interval);
            }
        });
    }

    async loadMetrics() {
        try {
            console.log("Loading metrics...");
            const result = await this.orm.call(
                "health.metrics",
                "get_metrics",
                []
            );
            console.log("Metrics loaded:", result);
            this.state.metrics = result;
            this.state.loading = false;
            this.state.error = null;
        } catch (error) {
            console.error("Failed to load metrics:", error);
            this.state.loading = false;
            this.state.error = error.message || "Failed to load metrics";

            if (!this.errorShown) {
                this.notification.add(
                    "Failed to load health metrics. Check server logs.",
                    { type: "danger" }
                );
                this.errorShown = true;
            }
        }
    }

    getStatus(metricName, value) {
        if (metricName === 'cpu' || metricName === 'memory' || metricName === 'disk') {
            if (value >= 90) return 'danger';
            if (value >= 70) return 'warning';
            return 'success';
        }
        return 'info';
    }

    getStatusText(metricName, value) {
        if (metricName === 'cpu' || metricName === 'memory' || metricName === 'disk') {
            if (value >= 90) return 'Critical';
            if (value >= 70) return 'Warning';
            return 'Healthy';
        }
        return 'Active';
    }
}

HealthDashboard.template = "erp_health_monitor.Dashboard";
registry.category("actions").add("erp_health_dashboard", HealthDashboard);
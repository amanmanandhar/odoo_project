# models/health_metrics.py
import psutil
import logging
from odoo import models, api
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class SystemMetrics(models.Model):
    _name = 'health.metrics'
    _description = 'System Metrics'

    @api.model
    def get_metrics(self):
        try:
            _logger.info("Getting health metrics...")

            # Get CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)

            # Get memory usage
            memory = psutil.virtual_memory()
            memory_percent = memory.percent

            # Get disk usage
            disk = psutil.disk_usage('/')
            disk_percent = disk.percent

            # Get active users count
            users_count = self.env['res.users'].search_count([('active', '=', True)])

            # Get total cron jobs (instead of failed ones)
            total_crons = self.env['ir.cron'].search_count([('active', '=', True)])

            # Get recently executed crons (last 24 hours)
            from datetime import datetime, timedelta
            yesterday = datetime.now() - timedelta(days=1)
            recent_crons = self.env['ir.cron'].search_count([
                ('lastcall', '>=', yesterday)
            ])

            metrics = {
                'cpu': round(cpu_percent, 2),
                'memory': round(memory_percent, 2),
                'disk': round(disk_percent, 2),
                'users': users_count,
                'failed_crons': total_crons - recent_crons  # Approximation of inactive crons
            }

            _logger.info(f"Metrics retrieved successfully: {metrics}")
            return metrics

        except Exception as e:
            _logger.error(f"Error getting metrics: {str(e)}", exc_info=True)
            raise UserError(f"Failed to get health metrics: {str(e)}")
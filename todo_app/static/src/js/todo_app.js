/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState, onWillStart } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

class TodoApp extends Component {
    setup(){
        this.orm = useService("orm")
        this.state = useState({
            tasks: [],
            newTask: "",
        });
        onWillStart(() => this.loadTasks());
    }
    async loadTasks() {
        this.state.tasks = await this.orm.searchRead(
            "todo.app",
            [],
            ["name", "is_done"]
        );
    }
    async addTask(){
        if (!this.state.newTask.trim()) return;
        await this.orm.create("todo.app", [{
            name: this.state.newTask,
        }]);
        this.state.newTask = "";
        await this.loadTasks();
    }
    async toggleTask(task) {
        const newStatus = !task.is_done;
        task.is_done = newStatus;
        await this.orm.write("todo.app", [task.id], {
            is_done: newStatus,
        });
    }
    async deleteTask(task) {

        await this.orm.unlink("todo.app",[task.id]);
        this.state.tasks = this.state.tasks.filter(t => t.id !== task.id);
        }
    onKeydown(ev){
        if (ev.key === "Enter") {
            this.addTask();
        }
    }
}
TodoApp.template = "todo_app.Main";
registry.category('actions').add('todo_app', TodoApp);
import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { standardFieldProps } from "@web/views/fields/standard_field_props";

export class BadgeOcupacionField extends Component {
    static template = "academia_curso.BadgeOcupacionField";
    static props = { ...standardFieldProps };

    get valor() {
        return this.props.record.data[this.props.name] || 0;
    }

    get colorClass() {
        if (this.valor >= 90) {
            return "text-bg-danger";
        } else if (this.valor >= 50) {
            return "text-bg-warning";
        }
        return "text-bg-success";
    }
}

registry.category("fields").add("badge_ocupacion", {
    component: BadgeOcupacionField,
    supportedTypes: ["float"],
});

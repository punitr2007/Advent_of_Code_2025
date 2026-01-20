import { SettingsForm } from "./settings-form";

export default function SettingsPage() {
    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-3xl font-bold tracking-tight font-headline">Settings</h1>
                <p className="text-muted-foreground">
                    Manage your account settings, safety preferences, and trust circles.
                </p>
            </div>
            <SettingsForm />
        </div>
    )
}

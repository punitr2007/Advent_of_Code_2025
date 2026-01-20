"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import { Switch } from "@/components/ui/switch";
import { CircleUserRound, Shield, Users } from "lucide-react";

export function SettingsForm() {
    return (
        <div className="space-y-8">
            <Card id="she-secure">
                <CardHeader>
                    <CardTitle className="flex items-center gap-3">
                        <Shield className="text-primary"/> She-Secure
                    </CardTitle>
                    <CardDescription>
                        Enable this option to exclusively join or offer rides with other verified female users. Your safety is our priority.
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <div className="flex items-center space-x-4">
                        <Switch id="she-secure-toggle" />
                        <Label htmlFor="she-secure-toggle" className="flex flex-col cursor-pointer">
                            <span className="font-medium">Enable She-Secure Mode</span>
                            <span className="text-xs text-muted-foreground">Only match with female drivers/passengers.</span>
                        </Label>
                    </div>
                </CardContent>
            </Card>

            <Card id="trust-circle">
                 <CardHeader>
                    <CardTitle className="flex items-center gap-3">
                        <Users className="text-primary"/> Trust Circle
                    </CardTitle>
                    <CardDescription>
                       Limit your ride matches to people from your trusted circles for added peace of mind.
                    </CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                    <div className="flex items-center space-x-3">
                        <Checkbox id="alumni" />
                        <Label htmlFor="alumni" className="cursor-pointer">Alumni Network</Label>
                    </div>
                     <div className="flex items-center space-x-3">
                        <Checkbox id="office" />
                        <Label htmlFor="office" className="cursor-pointer">Office Complex</Label>
                    </div>
                     <div className="flex items-center space-x-3">
                        <Checkbox id="society" />
                        <Label htmlFor="society" className="cursor-pointer">Residential Society</Label>
                    </div>
                </CardContent>
            </Card>

             <Card>
                <CardHeader>
                    <CardTitle className="flex items-center gap-3">
                        <CircleUserRound className="text-primary" /> Verification
                    </CardTitle>
                    <CardDescription>
                       Connect with Digilocker or a corporate SSO to verify your identity.
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <Button>
                        Connect with Digilocker
                    </Button>
                </CardContent>
            </Card>

            <div className="flex justify-end">
                <Button className="bg-accent text-accent-foreground hover:bg-accent/90">Save Preferences</Button>
            </div>
        </div>
    );
}

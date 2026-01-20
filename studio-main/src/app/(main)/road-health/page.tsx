import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Map } from "lucide-react";
import { HeatmapGenerator } from "./heatmap-generator";

export default function RoadHealthPage() {
    return (
        <div className="space-y-6">
            <div className="flex flex-col space-y-2">
                <h1 className="text-3xl font-bold tracking-tight font-headline">Road Health Heatmap</h1>
                <p className="text-muted-foreground">
                    Visualize road quality data collected by the Sah-Yatri community.
                </p>
            </div>
            <Card>
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <Map className="text-primary"/>
                        Live Heatmap
                    </CardTitle>
                    <CardDescription>
                        This map highlights areas with potholes and traffic bottlenecks based on aggregated sensor data from drivers.
                    </CardDescription>
                </CardHeader>
                <CardContent>
                    <HeatmapGenerator />
                </CardContent>
            </Card>
        </div>
    )
}

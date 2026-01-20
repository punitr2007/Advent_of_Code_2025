"use client";

import { Button } from "@/components/ui/button";
import { PlayCircle, Loader2 } from "lucide-react";
import Image from "next/image";
import { useState, useTransition } from "react";
import { generateRoadHealthHeatmapAction } from "./actions";
import { PlaceHolderImages } from "@/lib/placeholder-images";
import { useToast } from "@/hooks/use-toast";
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert";

export function HeatmapGenerator() {
    const [heatmapUri, setHeatmapUri] = useState<string | null>(null);
    const [isPending, startTransition] = useTransition();
    const { toast } = useToast();
    const placeholderMap = PlaceHolderImages.find(p => p.id === 'heatmap');

    const handleGenerateMap = () => {
        startTransition(async () => {
            // Mocking sensor data as per the flow's requirement
            const mockInput = {
                accelerometerData: "Simulated Z-axis spikes indicating potholes detected along the route...",
                gyroscopeData: "Simulated rotational data changes indicating sharp turns and road unevenness...",
                locationData: "Simulated GPS coordinates from Connaught Place to Cyber Hub, Gurgaon...",
            };
            const result = await generateRoadHealthHeatmapAction(mockInput);
            if (result.error) {
                 toast({
                    title: "Error Generating Heatmap",
                    description: result.error,
                    variant: "destructive",
                });
                setHeatmapUri(null);
            } else {
                 toast({
                    title: "Heatmap Generated!",
                    description: "Thank you for contributing to better roads.",
                });
                setHeatmapUri(result.heatmapDataUri ?? null);
            }
        });
    };

    return (
        <div className="space-y-4">
            <Alert className="bg-primary/5 border-primary/20">
                <AlertTitle>Become a Civic Sensor</AlertTitle>
                <AlertDescription>
                    Click the button below to simulate a drive. In a real trip, the app would collect sensor data in the background. Here, we'll use sample data to generate a heatmap with AI.
                </AlertDescription>
            </Alert>
            <div className="flex justify-center my-6">
                 <Button onClick={handleGenerateMap} disabled={isPending} size="lg" className="bg-accent text-accent-foreground hover:bg-accent/90">
                    {isPending ? (
                        <Loader2 className="mr-2 h-5 w-5 animate-spin" />
                    ) : (
                        <PlayCircle className="mr-2 h-5 w-5" />
                    )}
                    {isPending ? 'Analyzing Data...' : 'Start Drive & Generate Heatmap'}
                </Button>
            </div>
            <div className="mt-6 p-4 border-2 border-dashed rounded-lg min-h-[400px] flex items-center justify-center bg-muted/50">
                {isPending ? (
                     <div className="flex flex-col items-center gap-2 text-muted-foreground">
                        <Loader2 className="h-8 w-8 animate-spin"/>
                        <p>AI is analyzing the route data...</p>
                    </div>
                ) : heatmapUri ? (
                    <Image 
                        src={heatmapUri} 
                        alt="Generated Road Health Heatmap" 
                        width={800} 
                        height={600} 
                        className="rounded-md shadow-md object-cover"
                    />
                ) : (
                     <div className="text-center text-muted-foreground">
                        {placeholderMap && <Image src={placeholderMap.imageUrl} alt="Map placeholder" width={300} height={225} className="mx-auto rounded-lg opacity-50 mb-4" data-ai-hint={placeholderMap.imageHint}/>}
                        <p>Your generated heatmap will appear here.</p>
                     </div>
                )}
            </div>
        </div>
    )
}

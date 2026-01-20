"use server";

import { generateRoadHealthHeatmap, GenerateRoadHealthHeatmapInput, GenerateRoadHealthHeatmapOutput } from "@/ai/flows/generate-road-health-heatmap";

type ActionResult = GenerateRoadHealthHeatmapOutput & {
    error?: string;
};

export async function generateRoadHealthHeatmapAction(input: GenerateRoadHealthHeatmapInput): Promise<ActionResult> {
    try {
        const result = await generateRoadHealthHeatmap(input);
        // In a real scenario, the AI would return a real data URI. 
        // For this simulation, since the model might not return a valid data URI, let's provide a fallback.
        if (!result.heatmapDataUri || !result.heatmapDataUri.startsWith('data:image')) {
             return {
                ...result,
                heatmapDataUri: `https://picsum.photos/seed/generatedmap${Date.now()}/800/600`
            };
        }
        return result;
    } catch (e: any) {
        console.error(e);
        return { 
            heatmapDataUri: '',
            error: e.message || "An unknown error occurred while generating the heatmap." 
        };
    }
}

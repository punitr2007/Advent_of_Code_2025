'use server';

/**
 * @fileOverview Generates a road health heatmap based on accelerometer and gyroscope data.
 *
 * - generateRoadHealthHeatmap - A function that handles the generation of the road health heatmap.
 * - GenerateRoadHealthHeatmapInput - The input type for the generateRoadHealthHeatmap function.
 * - GenerateRoadHealthHeatmapOutput - The return type for the generateRoadHealthHeatmap function.
 */

import {ai} from '@/ai/genkit';
import {z} from 'genkit';

const GenerateRoadHealthHeatmapInputSchema = z.object({
  accelerometerData: z.string().describe('Accelerometer data collected during a ride.'),
  gyroscopeData: z.string().describe('Gyroscope data collected during a ride.'),
  locationData: z.string().describe('Location data collected during a ride.'),
});
export type GenerateRoadHealthHeatmapInput = z.infer<typeof GenerateRoadHealthHeatmapInputSchema>;

const GenerateRoadHealthHeatmapOutputSchema = z.object({
  heatmapDataUri: z
    .string()
    .describe(
      'A data URI representing the road health heatmap, which shows areas needing maintenance based on detected potholes and bottlenecks.'
    ),
});
export type GenerateRoadHealthHeatmapOutput = z.infer<typeof GenerateRoadHealthHeatmapOutputSchema>;

export async function generateRoadHealthHeatmap(
  input: GenerateRoadHealthHeatmapInput
): Promise<GenerateRoadHealthHeatmapOutput> {
  return generateRoadHealthHeatmapFlow(input);
}

const generateRoadHealthHeatmapPrompt = ai.definePrompt({
  name: 'generateRoadHealthHeatmapPrompt',
  input: {schema: GenerateRoadHealthHeatmapInputSchema},
  output: {schema: GenerateRoadHealthHeatmapOutputSchema},
  prompt: `You are an AI assistant designed to analyze sensor data from rides to identify road issues.

  You are provided with accelerometer, gyroscope, and location data collected during users' rides. Your task is to analyze this data to generate a road health heatmap, highlighting areas with potholes and traffic bottlenecks. The output should be a data URI representing the generated heatmap image.

  Here's the ride sensor data:
  Accelerometer Data: {{{accelerometerData}}}
  Gyroscope Data: {{{gyroscopeData}}}
  Location Data: {{{locationData}}}

  Based on this data, generate a road health heatmap.  The heatmap should use a color scale to represent the severity of road issues, with red indicating severe potholes or heavy traffic and green indicating smooth roads.  The heatmap should be returned as a data URI.

  Ensure the generated heatmap accurately reflects the analyzed sensor data, providing city planners with a clear and actionable visualization of road health.
`,
});

const generateRoadHealthHeatmapFlow = ai.defineFlow(
  {
    name: 'generateRoadHealthHeatmapFlow',
    inputSchema: GenerateRoadHealthHeatmapInputSchema,
    outputSchema: GenerateRoadHealthHeatmapOutputSchema,
  },
  async input => {
    const {output} = await generateRoadHealthHeatmapPrompt(input);
    return output!;
  }
);

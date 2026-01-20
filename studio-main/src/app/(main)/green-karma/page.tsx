import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { PlaceHolderImages } from "@/lib/placeholder-images";
import { Leaf, ParkingCircle, TrainFront } from "lucide-react";
import Image from "next/image";

const rewards = [
    {
        title: "Delhi Metro Credits",
        description: "Redeem your points for credits on your NCMC-compliant Metro Smart Card.",
        icon: TrainFront,
        points: "500 Points = ₹50",
        image: PlaceHolderImages.find(p => p.id === 'metro-card')
    },
    {
        title: "Feeder Perks",
        description: "Get parking fee waivers at Metro stations when you start or end your pool there.",
        icon: ParkingCircle,
        points: "Start a pool at Metro",
    }
]

export default function GreenKarmaPage() {
    return (
        <div className="space-y-6">
            <Card className="bg-gradient-to-r from-primary/80 to-primary text-primary-foreground">
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <Leaf />
                        Your Green Karma
                    </CardTitle>
                </CardHeader>
                <CardContent>
                    <div className="flex flex-col md:flex-row md:items-end justify-between gap-2">
                        <div>
                            <p className="text-sm">Total Points</p>
                            <p className="text-6xl font-bold">1,250</p>
                        </div>
                        <p className="text-lg">~ 125 kg of CO2 saved</p>
                    </div>
                </CardContent>
            </Card>
            
            <div>
                 <h2 className="text-2xl font-bold tracking-tight font-headline mb-4">Redeemable Rewards</h2>
                 <div className="grid gap-6 md:grid-cols-2">
                    {rewards.map(reward => (
                        <Card key={reward.title} className="overflow-hidden flex flex-col">
                            {reward.image && (
                                <div className="h-48 relative">
                                    <Image src={reward.image.imageUrl} alt={reward.image.description} fill className="object-cover" data-ai-hint={reward.image.imageHint}/>
                                </div>
                            )}
                             <CardHeader className="flex-grow">
                                <CardTitle className="flex items-center gap-2">
                                    <reward.icon className="text-accent" />
                                    {reward.title}
                                </CardTitle>
                                <CardDescription>{reward.description}</CardDescription>
                            </CardHeader>
                            <CardContent className="flex items-center justify-between">
                                <p className="font-semibold text-primary">{reward.points}</p>
                                <Button variant="outline" className="text-accent border-accent hover:bg-accent/10 hover:text-accent">Redeem</Button>
                            </CardContent>
                        </Card>
                    ))}
                 </div>
            </div>
        </div>
    )
}

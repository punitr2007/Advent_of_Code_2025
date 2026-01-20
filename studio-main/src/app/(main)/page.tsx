import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { PlaceHolderImages } from '@/lib/placeholder-images';
import { ArrowRight, Car, Leaf, Map, Route, UserPlus } from 'lucide-react';
import Image from 'next/image';
import Link from 'next/link';

export default function DashboardPage() {
    const heroImage = PlaceHolderImages.find(p => p.id === 'dashboard-hero');

    return (
        <div className="space-y-8">
            <div className="relative w-full h-64 md:h-80 rounded-xl overflow-hidden shadow-lg">
                {heroImage && 
                    <Image 
                        src={heroImage.imageUrl} 
                        alt={heroImage.description} 
                        fill 
                        className="object-cover" 
                        data-ai-hint={heroImage.imageHint}
                        priority
                    />
                }
                <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
                <div className="absolute bottom-0 left-0 p-6 md:p-8">
                    <h1 className="text-3xl md:text-5xl font-bold text-white font-headline">Welcome to Sah-Yatri</h1>
                    <p className="mt-2 text-lg md:text-xl text-white/90">Your community commute network.</p>
                </div>
            </div>

            <div className="grid gap-6 md:grid-cols-2">
                <Card className="flex flex-col">
                    <CardHeader>
                        <CardTitle className="flex items-center gap-2">
                            <Route className="text-primary" />
                            Start Your Journey
                        </CardTitle>
                        <CardDescription>Find a ride or offer seats in your car.</CardDescription>
                    </CardHeader>
                    <CardContent className="flex-grow flex items-center justify-center">
                        <div className="flex flex-wrap gap-4">
                            <Button size="lg">
                                <Car className="mr-2 h-5 w-5" /> Find a Ride
                            </Button>
                            <Button size="lg" variant="outline" className="text-primary border-primary hover:bg-primary/10 hover:text-primary">
                                <UserPlus className="mr-2 h-5 w-5" /> Offer a Ride
                            </Button>
                        </div>
                    </CardContent>
                </Card>

                 <Card>
                    <CardHeader>
                        <CardTitle className="flex items-center gap-2">
                            <Leaf className="text-primary" />
                            Green Karma
                        </CardTitle>
                        <CardDescription>Your contribution to a greener city.</CardDescription>
                    </CardHeader>
                    <CardContent className="flex items-center justify-between">
                        <div>
                            <p className="text-4xl font-bold text-primary">1,250</p>
                            <p className="text-muted-foreground">Points Earned</p>
                        </div>
                        <Link href="/green-karma" passHref>
                           <Button variant="ghost" className="text-accent hover:text-accent/90">
                                View Rewards <ArrowRight className="ml-2 h-4 w-4" />
                           </Button>
                        </Link>
                    </CardContent>
                </Card>
            </div>
            
            <Card>
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <Map className="text-accent" />
                        Civic Sensor Network
                    </CardTitle>
                    <CardDescription>Help map road quality across the city.</CardDescription>
                </CardHeader>
                <CardContent className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
                    <p className="text-muted-foreground max-w-xl">
                        While you drive, Sah-Yatri can passively analyze sensor data to detect potholes and bottlenecks, contributing to a live road-health heatmap for city authorities.
                    </p>
                     <Link href="/road-health" passHref>
                        <Button variant="default" className="bg-accent hover:bg-accent/80 text-accent-foreground shrink-0">
                            View Heatmap <ArrowRight className="ml-2 h-4 w-4" />
                        </Button>
                    </Link>
                </CardContent>
            </Card>

        </div>
    )
}

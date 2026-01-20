import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Car, Clock, MapPin, User, Users } from "lucide-react";

const rides = {
    upcoming: [
        { id: 1, from: "Connaught Place", to: "Cyber Hub, Gurgaon", time: "Tomorrow, 9:00 AM", status: "Confirmed", type: "Passenger", seats: 1, driver: "Priya S." },
    ],
    past: [
        { id: 2, from: "Saket", to: "Noida Film City", time: "Yesterday, 10:00 AM", status: "Completed", type: "Driver", seats: 2, passengers: ["Amit K.", "Rohan B."] },
        { id: 3, from: "Khan Market", to: "IGI Airport T3", time: "2 days ago, 6:00 PM", status: "Completed", type: "Passenger", seats: 1, driver: "Vikram R." },
    ]
}

export default function MyRidesPage() {
    return (
        <div className="space-y-6">
            <div>
                <h1 className="text-3xl font-bold tracking-tight font-headline">My Rides</h1>
                <p className="text-muted-foreground">
                    Manage your upcoming and past journeys.
                </p>
            </div>
            <Tabs defaultValue="upcoming" className="w-full">
                <TabsList className="grid w-full grid-cols-2">
                    <TabsTrigger value="upcoming">Upcoming</TabsTrigger>
                    <TabsTrigger value="past">Past</TabsTrigger>
                </TabsList>
                <TabsContent value="upcoming">
                    <div className="space-y-4 mt-4">
                        {rides.upcoming.length > 0 ? rides.upcoming.map(ride => (
                            <Card key={ride.id}>
                                <CardHeader>
                                    <div className="flex justify-between items-start">
                                        <div>
                                            <CardTitle className="flex items-center gap-2">Ride to {ride.to}</CardTitle>
                                            <CardDescription className="flex items-center gap-2 mt-1"><Clock className="h-4 w-4" /> {ride.time}</CardDescription>
                                        </div>
                                        <Badge>{ride.status}</Badge>
                                    </div>
                                </CardHeader>
                                <CardContent className="space-y-4">
                                     <div className="flex items-center gap-2 text-sm"><MapPin className="h-4 w-4 text-primary" /> <strong>From:</strong> {ride.from}</div>
                                     <div className="flex items-center gap-2 text-sm"><MapPin className="h-4 w-4 text-accent" /> <strong>To:</strong> {ride.to}</div>
                                     <div className="border-t pt-4 flex justify-between text-sm text-muted-foreground">
                                        <span className="flex items-center gap-2"><User className="h-4 w-4"/> Driver: {ride.driver}</span>
                                        <span className="flex items-center gap-2"><Users className="h-4 w-4"/> Seats: {ride.seats}</span>
                                     </div>
                                </CardContent>
                            </Card>
                        )) : <p className="text-muted-foreground text-center py-8">No upcoming rides scheduled.</p>}
                    </div>
                </TabsContent>
                <TabsContent value="past">
                     <div className="space-y-4 mt-4">
                        {rides.past.map(ride => (
                           <Card key={ride.id} className="opacity-80">
                                <CardHeader>
                                    <div className="flex justify-between items-start">
                                        <div>
                                            <CardTitle className="flex items-center gap-2">Ride to {ride.to}</CardTitle>
                                            <CardDescription className="flex items-center gap-2 mt-1"><Clock className="h-4 w-4" /> {ride.time}</CardDescription>
                                        </div>
                                        <Badge variant="outline">{ride.status}</Badge>
                                    </div>
                                </CardHeader>
                                <CardContent>
                                    <div className="flex justify-between text-sm text-muted-foreground">
                                        {ride.type === "Driver" ? 
                                            <span className="flex items-center gap-2"><Car className="h-4 w-4"/> You were the driver</span> :
                                            <span className="flex items-center gap-2"><User className="h-4 w-4"/> Driver: {ride.driver}</span>
                                        }
                                        <span className="flex items-center gap-2"><Users className="h-4 w-4"/> Seats: {ride.seats}</span>
                                    </div>
                                </CardContent>
                            </Card>
                        ))}
                    </div>
                </TabsContent>
            </Tabs>
        </div>
    )
}

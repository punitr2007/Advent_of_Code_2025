
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import {
  SidebarMenu,
  SidebarMenuItem,
  SidebarMenuButton,
  SidebarMenuSub,
  SidebarMenuSubButton,
} from '@/components/ui/sidebar';
import {
  Home,
  Map,
  Leaf,
  Settings,
  Route,
  Shield,
  ChevronRight,
} from 'lucide-react';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { cn } from '@/lib/utils';


const menuItems = [
  { href: '/', label: 'Dashboard', icon: Home, tooltip: 'Dashboard' },
  { href: '/my-rides', label: 'My Rides', icon: Route, tooltip: 'My Rides' },
  { href: '/road-health', label: 'Road Health', icon: Map, tooltip: 'Road Health' },
  { href: '/green-karma', label: 'Green Karma', icon: Leaf, tooltip: 'Green Karma' },
  {
    label: 'Safety & Trust',
    icon: Shield,
    tooltip: 'Safety',
    subItems: [
      { href: '/settings#she-secure', label: 'She-Secure' },
      { href: '/settings#trust-circle', label: 'Trust Circle' },
    ],
  },
  { href: '/settings', label: 'Settings', icon: Settings, tooltip: 'Settings' },
];

export function SidebarNav() {
  const pathname = usePathname();

  return (
    <SidebarMenu>
      {menuItems.map((item) => (
        <SidebarMenuItem key={item.label}>
          {item.subItems ? (
             <Collapsible>
              <CollapsibleTrigger asChild>
                <SidebarMenuButton
                  className="group/main-item w-full justify-start [&[data-state=open]>div>svg:last-child]:rotate-90"
                  isActive={item.subItems.some(sub => pathname.startsWith(sub.href.split('#')[0]))}
                  tooltip={{ children: item.tooltip }}
                >
                    <div className="flex w-full items-center justify-between">
                        <div className="flex items-center gap-2">
                            <item.icon />
                            <span>{item.label}</span>
                        </div>
                        <ChevronRight className="h-4 w-4 shrink-0 transition-transform duration-200" />
                    </div>
                </SidebarMenuButton>
              </CollapsibleTrigger>
              <CollapsibleContent>
                <SidebarMenuSub>
                  {item.subItems.map((subItem) => (
                    <SidebarMenuItem key={subItem.label}>
                      <SidebarMenuSubButton
                        asChild
                        isActive={pathname.startsWith(subItem.href.split('#')[0])}
                      >
                         <Link href={subItem.href}>
                          {subItem.label}
                        </Link>
                      </SidebarMenuSubButton>
                    </SidebarMenuItem>
                  ))}
                </SidebarMenuSub>
              </CollapsibleContent>
            </Collapsible>
          ) : (
            <SidebarMenuButton asChild isActive={pathname === item.href!} tooltip={{ children: item.tooltip }}>
              <Link href={item.href!}>
                <item.icon />
                <span>{item.label}</span>
              </Link>
            </SidebarMenuButton>
          )}
        </SidebarMenuItem>
      ))}
    </SidebarMenu>
  );
}

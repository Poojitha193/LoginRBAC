import { UserRole } from '@/types';

export interface MenuItem {
  label: string;
  href: string;
  icon: string;
  roles?: UserRole[];
}

export const menuItems: MenuItem[] = [
  {
    label: 'Overview',
    href: '/dashboard',
    icon: 'chart-pie',
  },
  {
    label: 'Analytics',
    href: '/dashboard/analytics',
    icon: 'chart-bar',
  },
  {
    label: 'Upload Data',
    href: '/dashboard/upload',
    icon: 'upload',
    roles: [UserRole.FINANCE_TEAM, UserRole.ADMIN],
  },
  {
    label: 'Users',
    href: '/dashboard/users',
    icon: 'users',
    roles: [UserRole.ADMIN],
  },
  {
    label: 'Settings',
    href: '/dashboard/settings',
    icon: 'cog',
  },
];
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import { UserRole } from '@/types';

interface NavItem {
  label: string;
  href: string;
  icon: string;
  roles?: UserRole[];
}

const navigation: NavItem[] = [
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

export default function Sidebar() {
  const pathname = usePathname();
  const { user } = useAuth();

  return (
    <div className="hidden lg:fixed lg:inset-y-0 lg:flex lg:w-64 lg:flex-col">
      <div className="flex flex-grow flex-col overflow-y-auto border-r border-gray-200 bg-white pt-5 pb-4">
        <div className="flex flex-shrink-0 items-center px-4">
          <Link href="/dashboard" className="flex items-center">
            <div className="h-8 w-8 rounded bg-indigo-600 flex items-center justify-center">
              <span className="text-xl font-bold text-white">PL</span>
            </div>
            <span className="ml-2 text-xl font-semibold text-gray-900">Analytics</span>
          </Link>
        </div>

        <nav className="mt-8 flex-1 space-y-1 bg-white px-2">
          {navigation.map((item) => {
            // Check if the user has permission to see this item
            if (item.roles && (!user || !item.roles.includes(user.role as UserRole))) {
              return null;
            }

            const isActive = pathname === item.href;

            return (
              <Link
                key={item.label}
                href={item.href}
                className={`group flex items-center px-2 py-2 text-sm font-medium rounded-md ${
                  isActive
                    ? 'bg-indigo-50 text-indigo-600'
                    : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                }`}
              >
                <i
                  className={`fas fa-${item.icon} mr-3 flex-shrink-0 h-6 w-6 ${
                    isActive ? 'text-indigo-600' : 'text-gray-400 group-hover:text-gray-500'
                  }`}
                ></i>
                {item.label}
              </Link>
            );
          })}
        </nav>
      </div>
    </div>
  );
}
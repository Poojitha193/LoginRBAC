"use client";

import React, { createContext, useContext, useEffect, useState } from 'react';
import { authAPI, userAPI } from '@/lib/api';
import { useRouter } from 'next/navigation';

export type User = {
  id: number;
  email: string;
  username: string;
  role: string;
  is_active: boolean;
};

interface AuthContextType {
  user: User | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    const init = async () => {
      const token = typeof window !== 'undefined' ? localStorage.getItem('token') : null;
      if (token) {
        try {
          const u = await userAPI.getCurrentUser();
          setUser(u);
        } catch (err) {
          console.warn('auto fetch user failed', err);
          localStorage.removeItem('token');
          document.cookie = 'token=;path=/;expires=Thu, 01 Jan 1970 00:00:00 GMT';
          setUser(null);
        }
      }
      setLoading(false);
    };
    init();
  }, []);

  const login = async (email: string, password: string) => {
    const resp = await authAPI.login({ email, password });
    const token = resp.access_token;
    localStorage.setItem('token', token);
    document.cookie = `token=${token}; path=/;`;
    const u = await userAPI.getCurrentUser();
    setUser(u);
  };

  const logout = () => {
    localStorage.removeItem('token');
    document.cookie = 'token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
    setUser(null);
    router.push('/login');
  };

  return (
    <AuthContext.Provider value={{ user, loading, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error('useAuth must be used within AuthProvider');
  return ctx;
}

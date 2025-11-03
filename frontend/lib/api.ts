const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

function getTokenFromStorage(): string | null {
  if (typeof window === 'undefined') return null;
  return localStorage.getItem('token') || null;
}

export const authAPI = {
  login: async (payload: { email: string; password: string }) => {
    const res = await fetch(`${API_BASE}/api/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(text || 'Login failed');
    }
    return res.json(); // { access_token, token_type }
  },
};

export const userAPI = {
  getCurrentUser: async () => {
    const token = getTokenFromStorage();
    if (!token) throw new Error('No token');
    const res = await fetch(`${API_BASE}/api/auth/me`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(text || 'Failed to fetch user');
    }
    return res.json();
  },
};

export default API_BASE;

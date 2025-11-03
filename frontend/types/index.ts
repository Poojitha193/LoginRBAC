export enum UserRole {
  PROJECT_MANAGER = 'project_manager',
  DELIVERY_MANAGER = 'delivery_manager',
  ACCOUNT_MANAGER = 'account_manager',
  FINANCE_TEAM = 'finance_team',
  ADMIN = 'admin',
}

export type User = {
  id: number;
  email: string;
  username: string;
  role: UserRole | string;
  is_active: boolean;
};

export interface UserCreate {
  first_name: string;
  last_name: string;
  email: string;
  phone?: string | null;
  password: string;
}

export interface UserUpdate {
  first_name?: string | null;
  last_name?: string | null;
  phone?: string | null;
  is_active?: boolean | null;
}

export interface UserResponse {
  id: string;
  first_name: string;
  last_name: string;
  email: string;
  phone: string | null;
  is_active: boolean;
  is_verified: boolean;
}

export interface AssignRoleRequest {
  role_ids: string[];
}

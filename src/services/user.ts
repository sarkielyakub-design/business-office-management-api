import { api } from "@/lib/api";

import type {
  AssignRoleRequest,
  UserCreate,
  UserResponse,
  UserUpdate,
} from "@/types/user";

export async function getUsers(): Promise<UserResponse[]> {
  const response = await api.get<UserResponse[]>(
    "/users/",
  );

  return response.data;
}

export async function getUser(
  userId: string,
): Promise<UserResponse> {
  const response = await api.get<UserResponse>(
    `/users/${userId}`,
  );

  return response.data;
}

export async function createUser(
  data: UserCreate,
): Promise<UserResponse> {
  const response = await api.post<UserResponse>(
    "/users/",
    data,
  );

  return response.data;
}

export async function updateUser(
  userId: string,
  data: UserUpdate,
): Promise<UserResponse> {
  const response = await api.put<UserResponse>(
    `/users/${userId}`,
    data,
  );

  return response.data;
}

export async function deleteUser(
  userId: string,
): Promise<void> {
  await api.delete(`/users/${userId}`);
}

export async function assignUserRoles(
  userId: string,
  data: AssignRoleRequest,
): Promise<{ message: string }> {
  const response = await api.post<{ message: string }>(
    `/users/${userId}/roles`,
    data,
  );

  return response.data;
}

export async function resetUserPassword(
  userId: string,
  newPassword: string,
): Promise<{ message: string }> {
  const response = await api.post<{ message: string }>(
    `/users/${userId}/reset-password`,
    null,
    {
      params: {
        new_password: newPassword,
      },
    },
  );

  return response.data;
}

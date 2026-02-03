import { createClient } from "@supabase/supabase-js";

export type SupabaseClientOptions = {
  url: string;
  anonKey: string;
};

export const createSupabaseClient = ({ url, anonKey }: SupabaseClientOptions) => {
  return createClient(url, anonKey);
};

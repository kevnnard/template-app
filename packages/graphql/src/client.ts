import { ApolloClient, HttpLink, InMemoryCache } from "@apollo/client";

export type ApolloClientOptions = {
  uri: string;
  headers?: Record<string, string>;
};

export const createApolloClient = ({ uri, headers }: ApolloClientOptions) => {
  return new ApolloClient({
    link: new HttpLink({ uri, headers }),
    cache: new InMemoryCache(),
  });
};

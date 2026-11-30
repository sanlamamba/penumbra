import { EventEmitter } from "node:events";

export interface CacheOptions {
  limit?: number;
  ttl?: number; // milliseconds, 0 keeps entries forever
}

type Entry<V> = { value: V; expires: number };

// Least-recently-used cache with an optional time to live.
export class LruCache<K, V> extends EventEmitter {
  private store = new Map<K, Entry<V>>();
  private readonly limit: number;
  private readonly ttl: number;

  constructor({ limit = 256, ttl = 0 }: CacheOptions = {}) {
    super();
    this.limit = limit;
    this.ttl = ttl;
  }

  get(key: K): V | undefined {
    const entry = this.store.get(key);
    if (!entry) return undefined;
    if (entry.expires && entry.expires < Date.now()) {
      this.store.delete(key);
      this.emit("expire", key);
      return undefined;
    }
    // re-insert to mark it as most recently used
    this.store.delete(key);
    this.store.set(key, entry);
    return entry.value;
  }

  set(key: K, value: V): this {
    const expires = this.ttl ? Date.now() + this.ttl : 0;
    this.store.delete(key);
    this.store.set(key, { value, expires });
    if (this.store.size > this.limit) {
      const oldest = this.store.keys().next().value!;
      this.store.delete(oldest);
      this.emit("evict", oldest);
    }
    return this;
  }
}

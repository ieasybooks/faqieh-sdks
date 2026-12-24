/** Ordinary integers are numbers; integers above JS's safe range are bigints. */
export type Int64 = number | bigint;
export function Int64FromJSON(value: any): Int64 { return value; }
export function Int64FromJSONTyped(value: any, _ignoreDiscriminator: boolean): Int64 { return value; }
export function Int64ToJSON(value: Int64 | null | undefined): any { return value; }
export function Int64ToJSONTyped(value: Int64 | null | undefined, _ignoreDiscriminator: boolean): any { return value; }

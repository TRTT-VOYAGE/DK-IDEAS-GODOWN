import type { Config } from "tailwindcss";
const config: Config = { content: ["./app/**/*.{js,ts,jsx,tsx,mdx}"], theme: { extend: { colors: { trtt: { pink:"#E98BAF", rose:"#B77991", gold:"#D6A542", midnight:"#11152D", cyan:"#67E8F9", diamond:"#FFD700" } } } }, plugins: [] };
export default config;
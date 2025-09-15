FROM node:20-alpine as deps
WORKDIR /app
COPY web/package.json web/package-lock.json* web/pnpm-lock.yaml* ./
RUN if [ -f pnpm-lock.yaml ]; then npm i -g pnpm && pnpm i --frozen-lockfile; else npm ci || npm i; fi

FROM node:20-alpine AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY web ./
RUN npm run build || (npm i && npm run build)

FROM node:20-alpine
WORKDIR /app
ENV HOST=0.0.0.0 PORT=3000
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/package.json ./package.json
RUN npm i -g serve
EXPOSE 3000
CMD ["serve", "-s", "dist", "-l", "3000"]



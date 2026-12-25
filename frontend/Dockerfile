ARG NODE_VERSION=24.14.0-alpine

# ==============================
# Build stage
# ==============================
FROM node:${NODE_VERSION} AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN --mount=type=cache,target=/root/.npm \
    npm ci

COPY . .

RUN npm run build

# ==============================
# Production stage
# ==============================
FROM node:${NODE_VERSION} AS runner

ENV NODE_ENV=production

WORKDIR /app

RUN --mount=type=cache,target=/root/.npm \
    npm install --global serve@14.2.6

COPY --link --from=builder /app/dist ./dist

USER node

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
    CMD wget -q --spider http://127.0.0.1:3000/ || exit 1

CMD ["serve", "-s", "dist", "-l", "3000"]
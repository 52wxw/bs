# 构建阶段
FROM node:16-alpine AS builder
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

# 运行阶段（Nginx部署）
FROM nginx:alpine
# 复制构建产物到Nginx
COPY --from=builder /app/dist /usr/share/nginx/html
# 复制Nginx配置（可选，用于跨域）
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]

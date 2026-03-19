FROM node:20-alpine

WORKDIR /app

# Copy package files
COPY frontend/package*.json ./

# Install dependencies
RUN npm install

# Copy source code
COPY frontend/src ./src
COPY frontend/*.html ./
COPY frontend/*.config.ts ./
COPY frontend/tsconfig*.json ./

# Expose port
EXPOSE 5173

# Run development server
CMD ["npm", "run", "dev"]

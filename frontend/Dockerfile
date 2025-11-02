FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY package.json yarn.lock ./

# Install dependencies
RUN yarn install --frozen-lockfile

# Copy application
COPY . .

# Build application
RUN yarn build

# Expose port
EXPOSE 3000

# Serve with static server
RUN yarn global add serve
CMD ["serve", "-s", "build", "-l", "3000"]

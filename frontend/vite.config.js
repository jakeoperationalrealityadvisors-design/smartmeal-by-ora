import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vitejs.dev/config/
export default defineConfig(({ mode }) => {
  // Load env file based on `mode`
  const env = loadEnv(mode, process.cwd(), '')
  
  return {
    plugins: [react()],
    resolve: {
      alias: {
        '@': path.resolve(__dirname, './src'),
      },
    },
    server: {
      port: 3000,
      host: '0.0.0.0',
      strictPort: true,
      allowedHosts: [
        'localhost',
        '127.0.0.1',
        '.emergentagent.com',
        '.emergentcf.cloud',
        '.preview.emergentagent.com',
      ],
    },
    build: {
      outDir: 'build',
      sourcemap: false,
    },
    define: {
      // Support for process.env (CRA compatibility)
      'process.env.REACT_APP_BACKEND_URL': JSON.stringify(env.REACT_APP_BACKEND_URL || ''),
    },
  }
})

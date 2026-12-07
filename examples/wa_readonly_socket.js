// Sanitized example: a Baileys socket configured for READING only.
// No credentials, chats or phone numbers are included. Paths are placeholders.
import makeWASocket, {
  useMultiFileAuthState,
  fetchLatestBaileysVersion,
  makeCacheableSignalKeyStore,
  Browsers,
} from '@whiskeysockets/baileys'
import pino from 'pino'

const AUTH_DIR = process.env.WA_AUTH_DIR ?? './auth' // never commit this folder
const logger = pino({ level: 'silent' })

export async function openReadOnlySession(onMessages) {
  const { state, saveCreds } = await useMultiFileAuthState(AUTH_DIR)
  const { version } = await fetchLatestBaileysVersion()

  const sock = makeWASocket({
    version,
    auth: {
      creds: state.creds,
      keys: makeCacheableSignalKeyStore(state.keys, logger),
    },
    logger,
    printQRInTerminal: false,
    markOnlineOnConnect: false, // do not show the owner as online
    syncFullHistory: false,
    browser: Browsers.ubuntu('Chrome'),
  })

  sock.ev.on('creds.update', saveCreds)
  sock.ev.on('messages.upsert', ({ messages }) => onMessages(messages))

  sock.ev.on('connection.update', ({ connection, lastDisconnect }) => {
    if (connection !== 'close') return
    const code = lastDisconnect?.error?.output?.statusCode
    if (code === 401 /* loggedOut */) {
      // Record the state and stop. Never relink or delete AUTH_DIR automatically:
      // a human must rescan the QR code.
      console.error('Session logged out. Human re-link required.')
      process.exit(2)
    }
    // Any other close: reconnect with backoff (omitted here for brevity).
  })

  // Rules enforced by omission:
  //   - never call sock.readMessages(...)
  //   - never call sock.chatModify({ markRead: true }, ...)
  //   - never call sock.sendReceipt(...) / sendPresenceUpdate('available')
  return sock
}

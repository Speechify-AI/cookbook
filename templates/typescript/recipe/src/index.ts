import "dotenv/config";

const token = process.env.SPEECHIFY_API_KEY;
if (!token) {
  throw new Error("Set SPEECHIFY_API_KEY (copy .env.example to .env).");
}

async function main() {
  // TODO: write your recipe here. See agents/speechify-tts.md for the API surface.
  const res = await fetch("https://api.speechify.ai/v1/audio/models", {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!res.ok) throw new Error(await res.text());
  console.log(await res.json());
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});

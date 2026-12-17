import sharp from 'sharp'

const path = process.argv[2]
try {
  const image = sharp(path, { failOn: 'warning' })
  const { format, width, height } = await image.metadata()
  await image.raw().toBuffer()
  console.log(JSON.stringify({ parse: 'ok', format, width, height }))
} catch {
  console.log(JSON.stringify({ parse: 'invalid_raster' }))
}

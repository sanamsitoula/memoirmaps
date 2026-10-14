package com.memoirmaps.app.engine

import android.content.Context
import android.graphics.*
import android.util.AttributeSet
import android.view.MotionEvent
import android.view.ScaleGestureDetector
import android.view.View
import com.memoirmaps.app.data.PosterConfig

class PosterCanvasView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    var config: PosterConfig = PosterConfig()
        set(value) {
            field = value
            invalidate()
        }

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val textPaint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val path = Path()

    private var lastTouchX = 0f
    private var lastTouchY = 0f
    private var isDragging = false

    private val scaleDetector = ScaleGestureDetector(context, object : ScaleGestureDetector.SimpleOnScaleGestureListener() {
        override fun onScale(detector: ScaleGestureDetector): Boolean {
            config.zoom = (config.zoom * detector.scaleFactor).coerceIn(0.6f, 3.0f)
            invalidate()
            return true
        }
    })

    override fun onTouchEvent(event: MotionEvent): Boolean {
        scaleDetector.onTouchEvent(event)
        when (event.actionMasked) {
            MotionEvent.ACTION_DOWN -> {
                lastTouchX = event.x
                lastTouchY = event.y
                isDragging = true
            }
            MotionEvent.ACTION_MOVE -> {
                if (isDragging && !scaleDetector.isInProgress) {
                    val dx = event.x - lastTouchX
                    val dy = event.y - lastTouchY
                    config.panX += dx
                    config.panY += dy
                    lastTouchX = event.x
                    lastTouchY = event.y
                    invalidate()
                }
            }
            MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                isDragging = false
            }
        }
        return true
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        val w = width.toFloat()
        val h = height.toFloat()
        val palette = MapStyleEngine.getPalette(config.styleId)

        // 1. Background Fill
        canvas.drawColor(palette.bg)

        // 2. Margins
        val margin = w * 0.06f
        val mapW = w - margin * 2
        val mapH = h * 0.68f
        val mapX = margin
        val mapY = margin

        canvas.save()

        // 3. Shape Mask Clipping
        path.reset()
        if (config.shapeMask == "circle") {
            val r = Math.min(mapW, mapH) / 2
            path.addCircle(mapX + mapW / 2, mapY + mapH / 2, r, Path.Direction.CW)
            canvas.clipPath(path)
        } else if (config.shapeMask == "heart") {
            val cx = mapX + mapW / 2
            val cy = mapY + mapH / 2 - 10
            val size = Math.min(mapW, mapH) * 0.42f
            path.moveTo(cx, cy + size * 0.4f)
            path.cubicTo(cx, cy, cx - size, cy - size * 0.6f, cx - size, cy)
            path.cubicTo(cx - size, cy + size * 0.6f, cx, cy + size * 1.1f, cx, cy + size * 1.4f)
            path.cubicTo(cx, cy + size * 1.1f, cx + size, cy + size * 0.6f, cx + size, cy)
            path.cubicTo(cx + size, cy - size * 0.6f, cx, cy, cx, cy + size * 0.4f)
            canvas.clipPath(path)
        } else {
            path.addRect(mapX, mapY, mapX + mapW, mapY + mapH, Path.Direction.CW)
            canvas.clipPath(path)
        }

        // 4. Map / Celestial Render
        if (config.productType == "star_map") {
            drawCelestialSky(canvas, mapX, mapY, mapW, mapH, palette)
        } else {
            drawVectorStreets(canvas, mapX, mapY, mapW, mapH, palette)
        }

        canvas.restore()

        // 5. Border
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = 2f
        if (config.shapeMask == "circle") {
            val r = Math.min(mapW, mapH) / 2
            canvas.drawCircle(mapX + mapW / 2, mapY + mapH / 2, r, paint)
        } else {
            canvas.drawRect(mapX, mapY, mapX + mapW, mapY + mapH, paint)
        }

        // 6. Typography
        val textY = mapY + mapH + 30f
        textPaint.textAlign = Paint.Align.CENTER
        textPaint.isFakeBoldText = true
        textPaint.color = palette.text
        textPaint.textSize = w * 0.056f
        canvas.drawText(config.headline.uppercase(), w / 2, textY + 28f, textPaint)

        textPaint.isFakeBoldText = false
        textPaint.textSize = w * 0.028f
        textPaint.color = Color.parseColor("#556477")
        canvas.drawText(config.subtitle, w / 2, textY + 68f, textPaint)

        // Date & Coordinates
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = 1f
        canvas.drawLine(w / 2 - 40, textY + 84f, w / 2 + 40, textY + 84f, paint)

        val dateText = if (config.calendarMode == "BS") config.dateBs else config.dateAd
        textPaint.color = palette.text
        textPaint.textSize = w * 0.024f
        canvas.drawText(dateText, w / 2, textY + 112f, textPaint)

        textPaint.color = Color.parseColor("#718096")
        textPaint.textSize = w * 0.020f
        canvas.drawText(config.coordinates, w / 2, textY + 138f, textPaint)
    }

    private fun drawVectorStreets(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        paint.style = Paint.Style.FILL
        paint.color = pal.water
        canvas.drawCircle(x + w * 0.75f + config.panX, y + h * 0.35f + config.panY, w * 0.32f, paint)

        paint.style = Paint.Style.STROKE
        paint.color = pal.roads
        paint.strokeWidth = 2f * config.zoom
        val step = 32f * config.zoom
        var gx = -100f
        while (gx < w + 200f) {
            canvas.drawLine(x + gx + config.panX, y - 50, x + gx + config.panX + 60, y + h + 50, paint)
            gx += step
        }

        paint.color = pal.majorRoads
        paint.strokeWidth = 5f * config.zoom
        canvas.drawOval(
            RectF(
                x + w * 0.15f + config.panX, y + h * 0.2f + config.panY,
                x + w * 0.85f + config.panX, y + h * 0.8f + config.panY
            ),
            paint
        )
    }

    private fun drawCelestialSky(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        paint.style = Paint.Style.FILL
        paint.color = Color.parseColor("#09101A")
        val cx = x + w / 2
        val cy = y + h / 2
        val r = Math.min(w, h) * 0.45f
        canvas.drawCircle(cx, cy, r, paint)

        paint.color = Color.WHITE
        for (i in 0..120) {
            val ang = Math.random() * Math.PI * 2
            val dist = Math.sqrt(Math.random()) * r * 0.95f
            val px = (cx + Math.cos(ang) * dist).toFloat()
            val py = (cy + Math.sin(ang) * dist).toFloat()
            canvas.drawCircle(px, py, 1.5f, paint)
        }
    }
}

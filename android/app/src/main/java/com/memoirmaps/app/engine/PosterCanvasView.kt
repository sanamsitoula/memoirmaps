package com.memoirmaps.app.engine

import android.content.Context
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.DashPathEffect
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.util.AttributeSet
import android.view.MotionEvent
import android.view.ScaleGestureDetector
import android.view.View
import com.memoirmaps.app.data.PosterConfig
import java.util.Random
import kotlin.math.cos
import kotlin.math.min
import kotlin.math.sin
import kotlin.math.sqrt

class PosterCanvasView @JvmOverloads constructor(
    context: Context,
    attrs: AttributeSet? = null,
    defStyleAttr: Int = 0
) : View(context, attrs, defStyleAttr) {

    var config: PosterConfig = PosterConfig()
        set(value) {
            field = value
            requestLayout()
            invalidate()
        }

    var showFrame: Boolean = false
        set(value) {
            field = value
            requestLayout()
            invalidate()
        }

    var isInteractive: Boolean = true

    fun refreshDisplay() {
        requestLayout()
        invalidate()
    }

    private val paint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val textPaint = Paint(Paint.ANTI_ALIAS_FLAG)
    private val path = Path()

    private var lastTouchX = 0f
    private var lastTouchY = 0f
    private var isDragging = false

    private val scaleDetector = ScaleGestureDetector(
        context,
        object : ScaleGestureDetector.SimpleOnScaleGestureListener() {
            override fun onScale(detector: ScaleGestureDetector): Boolean {
                config.zoom = (config.zoom * detector.scaleFactor).coerceIn(0.6f, 3.0f)
                invalidate()
                return true
            }
        }
    )

    override fun onTouchEvent(event: MotionEvent): Boolean {
        if (!isInteractive) return false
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

    override fun onMeasure(widthMeasureSpec: Int, heightMeasureSpec: Int) {
        val widthMode = MeasureSpec.getMode(widthMeasureSpec)
        val heightMode = MeasureSpec.getMode(heightMeasureSpec)
        val specW = MeasureSpec.getSize(widthMeasureSpec)
        val specH = MeasureSpec.getSize(heightMeasureSpec)

        val fallbackW = (280f * resources.displayMetrics.density).toInt()
        val fallbackH = (396f * resources.displayMetrics.density).toInt()

        val availW = if (widthMode == MeasureSpec.UNSPECIFIED || specW <= 0) fallbackW else specW
        val availH = if (heightMode == MeasureSpec.UNSPECIFIED || specH <= 0) fallbackH else specH

        val ratio = config.aspectRatio()
        val scale = config.previewScaleFactor()

        val maxW: Float
        val maxH: Float
        if (availW.toFloat() / availH.toFloat() > ratio) {
            maxH = availH.toFloat()
            maxW = maxH * ratio
        } else {
            maxW = availW.toFloat()
            maxH = maxW / ratio
        }

        val targetW = (maxW * scale).toInt().coerceAtLeast(1)
        val targetH = (maxH * scale).toInt().coerceAtLeast(1)

        val measuredW = if (widthMode == MeasureSpec.EXACTLY) specW else targetW.coerceAtMost(availW)
        val measuredH = if (heightMode == MeasureSpec.EXACTLY) specH else targetH.coerceAtMost(availH)
        setMeasuredDimension(measuredW, measuredH)
    }

    override fun onDraw(canvas: Canvas) {
        super.onDraw(canvas)
        if (width <= 0 || height <= 0) return
        drawPosterToCanvas(canvas, width.toFloat(), height.toFloat())
    }

    fun exportBitmap(widthPx: Int = 1200): Bitmap {
        val heightPx = (widthPx / config.aspectRatio()).toInt().coerceAtLeast(1)
        val bmp = Bitmap.createBitmap(widthPx, heightPx, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        val prevFrame = showFrame
        showFrame = false
        drawPosterToCanvas(canvas, widthPx.toFloat(), heightPx.toFloat())
        showFrame = prevFrame
        return bmp
    }

    private fun drawPosterToCanvas(canvas: Canvas, totalW: Float, totalH: Float) {
        val palette = MapStyleEngine.getPalette(config.styleId)

        var contentLeft = 0f
        var contentTop = 0f
        var contentW = totalW
        var contentH = totalH

        val renderFramedBorder = showFrame && config.frameId != "none"
        if (renderFramedBorder) {
            val frameWidth = min(totalW, totalH) * 0.058f
            val matPad = min(totalW, totalH) * 0.036f
            val (frameColor, outerEdgeColor) = when (config.frameId) {
                "matte_black" -> Color.parseColor("#18181B") to Color.parseColor("#3F3F46")
                "pure_white" -> Color.parseColor("#FAF8F5") to Color.parseColor("#CFC8BC")
                else -> Color.parseColor("#9D7446") to Color.parseColor("#7C5932")
            }
            // Outer frame
            canvas.drawColor(frameColor)
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 2.5f
            paint.color = outerEdgeColor
            canvas.drawRect(1.25f, 1.25f, totalW - 1.25f, totalH - 1.25f, paint)

            // Inner mat
            paint.style = Paint.Style.FILL
            paint.color = Color.parseColor("#F5F2EB")
            canvas.drawRect(
                frameWidth,
                frameWidth,
                totalW - frameWidth,
                totalH - frameWidth,
                paint
            )
            // Subtle bevel line
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 2f
            paint.color = Color.parseColor("#D6CFC2")
            canvas.drawRect(
                frameWidth + matPad,
                frameWidth + matPad,
                totalW - frameWidth - matPad,
                totalH - frameWidth - matPad,
                paint
            )
            val inset = frameWidth + matPad
            contentLeft = inset
            contentTop = inset
            contentW = totalW - inset * 2f
            contentH = totalH - inset * 2f
        }

        canvas.save()
        canvas.translate(contentLeft, contentTop)

        // 1. Background Fill
        paint.style = Paint.Style.FILL
        paint.color = palette.bg
        canvas.drawRect(0f, 0f, contentW, contentH, paint)

        // 2. Margins
        val margin = contentW * 0.07f
        val mapW = contentW - margin * 2f
        val mapH = contentH * 0.66f
        val mapX = margin
        val mapY = margin

        canvas.save()

        // 3. Shape Mask Clipping
        buildMaskPath(path, config.shapeMask, mapX, mapY, mapW, mapH)
        canvas.clipPath(path)

        // 4. Map / Celestial / Trek Render
        when (config.productType) {
            "star_map" -> drawCelestialSky(canvas, mapX, mapY, mapW, mapH, palette)
            "trek_map" -> drawTrekRoute(canvas, mapX, mapY, mapW, mapH, palette)
            else -> drawVectorStreets(canvas, mapX, mapY, mapW, mapH, palette)
        }

        canvas.restore()

        // 5. Crisp Shape Border
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = (contentW * 0.004f).coerceAtLeast(1.5f)
        paint.pathEffect = null
        canvas.drawPath(path, paint)

        // 6. Typography
        val textBaseY = mapY + mapH + contentH * 0.055f
        textPaint.textAlign = Paint.Align.CENTER
        textPaint.isFakeBoldText = true
        textPaint.color = palette.text
        textPaint.textSize = (contentW * 0.058f).coerceAtLeast(14f)
        val safeHeadline = config.headline.ifBlank { config.locationName }.uppercase()
        canvas.drawText(safeHeadline, contentW / 2f, textBaseY + contentH * 0.03f, textPaint)

        textPaint.isFakeBoldText = false
        textPaint.textSize = (contentW * 0.031f).coerceAtLeast(10f)
        textPaint.color = adjustAlpha(palette.text, 0.72f)
        canvas.drawText(config.subtitle, contentW / 2f, textBaseY + contentH * 0.075f, textPaint)

        // Divider + Date & Coordinates
        paint.style = Paint.Style.STROKE
        paint.color = palette.accent
        paint.strokeWidth = (contentW * 0.0025f).coerceAtLeast(1f)
        val divY = textBaseY + contentH * 0.10f
        canvas.drawLine(contentW / 2f - contentW * 0.08f, divY, contentW / 2f + contentW * 0.08f, divY, paint)

        val dateText = if (config.calendarMode == "BS") config.dateBs else config.dateAd
        textPaint.color = palette.text
        textPaint.textSize = (contentW * 0.025f).coerceAtLeast(9f)
        canvas.drawText(dateText, contentW / 2f, divY + contentH * 0.038f, textPaint)

        textPaint.color = adjustAlpha(palette.text, 0.60f)
        textPaint.textSize = (contentW * 0.021f).coerceAtLeast(8f)
        canvas.drawText(config.coordinates, contentW / 2f, divY + contentH * 0.070f, textPaint)

        canvas.restore()

        if (showFrame && config.frameId == "none") {
            paint.style = Paint.Style.STROKE
            paint.strokeWidth = 2.5f
            paint.color = Color.parseColor("#CFC8BC")
            canvas.drawRect(1.25f, 1.25f, totalW - 1.25f, totalH - 1.25f, paint)
        }
    }

    private fun buildMaskPath(out: Path, shapeMask: String, x: Float, y: Float, w: Float, h: Float) {
        out.reset()
        when (shapeMask) {
            "circle" -> {
                val r = min(w, h) * 0.48f
                out.addCircle(x + w / 2f, y + h / 2f, r, Path.Direction.CW)
            }
            "heart" -> {
                val cx = x + w / 2f
                val cy = y + h / 2f - h * 0.04f
                val size = min(w, h) * 0.38f
                out.moveTo(cx, cy + size * 0.35f)
                out.cubicTo(cx, cy, cx - size, cy - size * 0.65f, cx - size, cy)
                out.cubicTo(cx - size, cy + size * 0.58f, cx, cy + size * 1.05f, cx, cy + size * 1.32f)
                out.cubicTo(cx, cy + size * 1.05f, cx + size, cy + size * 0.58f, cx + size, cy)
                out.cubicTo(cx + size, cy - size * 0.65f, cx, cy, cx, cy + size * 0.35f)
                out.close()
            }
            else -> {
                out.addRect(x, y, x + w, y + h, Path.Direction.CW)
            }
        }
    }

    private fun drawVectorStreets(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        val seed = (config.locationName + config.coordinates).hashCode().toLong()
        val rng = Random(seed)

        // Subtle base fill
        paint.style = Paint.Style.FILL
        paint.color = pal.buildings
        canvas.drawRect(x, y, x + w, y + h, paint)

        // River / Lake feature
        paint.color = pal.water
        val riverPath = Path()
        val ry1 = y + h * (0.25f + rng.nextFloat() * 0.25f)
        val ry2 = y + h * (0.55f + rng.nextFloat() * 0.25f)
        riverPath.moveTo(x - w * 0.1f, ry1)
        riverPath.cubicTo(
            x + w * 0.35f + config.panX, ry1 - h * 0.12f + config.panY,
            x + w * 0.65f + config.panX, ry2 + h * 0.12f + config.panY,
            x + w * 1.1f, ry2
        )
        paint.style = Paint.Style.STROKE
        paint.strokeWidth = w * 0.08f * config.zoom
        paint.strokeCap = Paint.Cap.ROUND
        canvas.drawPath(riverPath, paint)

        // Secondary street grid
        paint.color = pal.roads
        paint.strokeWidth = (w * 0.0045f * config.zoom).coerceAtLeast(1.2f)
        val angle = (rng.nextFloat() - 0.5f) * 28f
        canvas.save()
        canvas.rotate(angle, x + w / 2f, y + h / 2f)
        val step = (w * 0.065f * config.zoom).coerceAtLeast(16f)
        var gx = -w * 0.4f
        while (gx < w * 1.4f) {
            canvas.drawLine(x + gx + config.panX * 0.6f, y - h * 0.3f, x + gx + config.panX * 0.6f, y + h * 1.3f, paint)
            gx += step
        }
        var gy = -h * 0.4f
        while (gy < h * 1.4f) {
            canvas.drawLine(x - w * 0.3f, y + gy + config.panY * 0.6f, x + w * 1.3f, y + gy + config.panY * 0.6f, paint)
            gy += step * 1.1f
        }
        canvas.restore()

        // Major arterial roads & ring road
        paint.color = pal.majorRoads
        paint.strokeWidth = (w * 0.011f * config.zoom).coerceAtLeast(2.5f)
        canvas.drawOval(
            RectF(
                x + w * 0.18f + config.panX,
                y + h * 0.22f + config.panY,
                x + w * 0.82f + config.panX,
                y + h * 0.78f + config.panY
            ),
            paint
        )
        canvas.drawLine(x, y + h * 0.5f + config.panY, x + w, y + h * 0.44f + config.panY, paint)
        canvas.drawLine(x + w * 0.48f + config.panX, y, x + w * 0.54f + config.panX, y + h, paint)

        // Center memoir pin
        if (config.showMarker) {
            val px = x + w / 2f + config.panX * 0.4f
            val py = y + h / 2f + config.panY * 0.4f
            paint.style = Paint.Style.FILL
            paint.color = pal.accent
            canvas.drawCircle(px, py, w * 0.025f, paint)
            paint.color = pal.bg
            canvas.drawCircle(px, py, w * 0.011f, paint)
        }
    }

    private fun drawTrekRoute(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        paint.style = Paint.Style.FILL
        paint.color = pal.bg
        canvas.drawRect(x, y, x + w, y + h, paint)

        // Topographic contour rings
        paint.style = Paint.Style.STROKE
        paint.color = pal.roads
        paint.strokeWidth = (w * 0.004f).coerceAtLeast(1.2f)
        val cx = x + w * 0.52f + config.panX * 0.4f
        val cy = y + h * 0.46f + config.panY * 0.4f
        for (i in 1..7) {
            val rx = w * 0.07f * i * config.zoom
            val ry = h * 0.06f * i * config.zoom
            canvas.drawOval(RectF(cx - rx, cy - ry, cx + rx, cy + ry), paint)
        }

        // Dashed Himalayan trek trail
        val trail = Path().apply {
            moveTo(x + w * 0.16f + config.panX, y + h * 0.78f + config.panY)
            cubicTo(
                x + w * 0.35f + config.panX, y + h * 0.62f + config.panY,
                x + w * 0.48f + config.panX, y + h * 0.48f + config.panY,
                x + w * 0.76f + config.panX, y + h * 0.24f + config.panY
            )
        }
        paint.color = pal.accent
        paint.strokeWidth = (w * 0.012f).coerceAtLeast(3f)
        paint.pathEffect = DashPathEffect(floatArrayOf(14f, 8f), 0f)
        canvas.drawPath(trail, paint)
        paint.pathEffect = null

        // Summit marker
        paint.style = Paint.Style.FILL
        canvas.drawCircle(x + w * 0.76f + config.panX, y + h * 0.24f + config.panY, w * 0.022f, paint)
    }

    private fun drawCelestialSky(canvas: Canvas, x: Float, y: Float, w: Float, h: Float, pal: MapPalette) {
        val seed = (config.dateAd + config.coordinates + config.locationName).hashCode().toLong()
        val rng = Random(seed)

        paint.style = Paint.Style.FILL
        paint.color = if (config.styleId == "minimal_light") Color.parseColor("#0D1B2A") else pal.bg
        canvas.drawRect(x, y, x + w, y + h, paint)

        val cx = x + w / 2f + config.panX * 0.35f
        val cy = y + h / 2f + config.panY * 0.35f
        val r = min(w, h) * 0.44f * config.zoom.coerceIn(0.8f, 1.35f)

        // Outer celestial sphere ring & subtle grid
        paint.style = Paint.Style.FILL
        paint.color = Color.parseColor("#08101C")
        canvas.drawCircle(cx, cy, r, paint)

        paint.style = Paint.Style.STROKE
        paint.color = Color.argb(65, 255, 255, 255)
        paint.strokeWidth = 1.5f
        canvas.drawCircle(cx, cy, r, paint)
        canvas.drawCircle(cx, cy, r * 0.66f, paint)
        canvas.drawCircle(cx, cy, r * 0.33f, paint)
        canvas.drawLine(cx - r, cy, cx + r, cy, paint)
        canvas.drawLine(cx, cy - r, cx, cy + r, paint)

        // Deterministic constellation points
        val starCoords = mutableListOf<Pair<Float, Float>>()
        paint.style = Paint.Style.FILL
        for (i in 0 until 135) {
            val ang = rng.nextDouble() * Math.PI * 2.0
            val dist = sqrt(rng.nextDouble()) * r * 0.94
            val px = (cx + cos(ang) * dist).toFloat()
            val py = (cy + sin(ang) * dist).toFloat()
            val mag = when {
                i < 12 -> w * 0.008f
                i < 38 -> w * 0.005f
                else -> w * 0.0028f
            }
            paint.color = if (i < 12) Color.parseColor("#FDE68A") else Color.argb(215, 255, 255, 255)
            canvas.drawCircle(px, py, mag.coerceAtLeast(1.2f), paint)
            if (i < 14) starCoords.add(px to py)
        }

        // Constellation lines
        paint.style = Paint.Style.STROKE
        paint.color = Color.argb(110, 217, 164, 65)
        paint.strokeWidth = (w * 0.003f).coerceAtLeast(1f)
        for (i in 0 until starCoords.size - 1 step 2) {
            val (x1, y1) = starCoords[i]
            val (x2, y2) = starCoords[i + 1]
            canvas.drawLine(x1, y1, x2, y2, paint)
        }
    }

    private fun adjustAlpha(color: Int, factor: Float): Int {
        val alpha = (Color.alpha(color) * factor).toInt().coerceIn(0, 255)
        return Color.argb(alpha, Color.red(color), Color.green(color), Color.blue(color))
    }
}

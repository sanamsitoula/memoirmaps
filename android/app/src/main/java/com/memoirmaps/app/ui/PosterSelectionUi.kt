package com.memoirmaps.app.ui

import android.content.Context
import android.content.res.ColorStateList
import android.graphics.Color
import android.widget.Button
import androidx.core.content.ContextCompat
import com.google.android.material.button.MaterialButton
import com.memoirmaps.app.R

object PosterSelectionUi {

    fun styleChipGroup(
        buttons: Map<String, Button?>,
        selectedId: String,
        context: Context,
        unselectedBgColor: Int = ContextCompat.getColor(context, R.color.color_white)
    ) {
        val ink = ContextCompat.getColor(context, R.color.color_ink)
        val paper = ContextCompat.getColor(context, R.color.color_paper)
        val border = Color.parseColor("#D6CFC2")
        val strokePx = dpToPx(1f, context)

        buttons.forEach { (id, btn) ->
            if (btn == null) return@forEach
            val isSelected = id == selectedId
            btn.backgroundTintList = ColorStateList.valueOf(if (isSelected) ink else unselectedBgColor)
            btn.setTextColor(if (isSelected) paper else ink)
            if (btn is MaterialButton) {
                btn.strokeWidth = if (isSelected) 0 else strokePx
                btn.strokeColor = ColorStateList.valueOf(border)
            }
        }
    }

    fun styleSwatchGroup(
        buttons: Map<String, Button?>,
        selectedId: String,
        darkIds: Set<String>,
        context: Context
    ) {
        val ink = ContextCompat.getColor(context, R.color.color_ink)
        val gold = ContextCompat.getColor(context, R.color.color_gold)
        val subtleBorder = Color.parseColor("#D6CFC2")
        val activeStrokePx = dpToPx(2.5f, context)
        val inactiveStrokePx = dpToPx(1f, context)

        buttons.forEach { (id, btn) ->
            if (btn !is MaterialButton) return@forEach
            val isSelected = id == selectedId
            if (isSelected) {
                btn.strokeWidth = activeStrokePx
                val ringColor = if (id in darkIds) gold else ink
                btn.strokeColor = ColorStateList.valueOf(ringColor)
            } else {
                btn.strokeWidth = inactiveStrokePx
                btn.strokeColor = ColorStateList.valueOf(subtleBorder)
            }
        }
    }

    private fun dpToPx(dp: Float, context: Context): Int {
        return (dp * context.resources.displayMetrics.density).toInt().coerceAtLeast(1)
    }
}

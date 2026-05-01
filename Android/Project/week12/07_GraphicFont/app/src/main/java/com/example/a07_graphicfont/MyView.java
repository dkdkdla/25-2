package com.example.a07_graphicfont;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.graphics.Typeface;
import android.view.View;

public class MyView extends View {
    public MyView(Context context) {
        super(context);
        setBackgroundColor(Color.YELLOW);
    }

    @Override
    protected void onDraw(Canvas canvas) {
        Typeface myFont;
        Paint paint = new Paint();
        paint.setAntiAlias(true);
        myFont = Typeface.createFromAsset(getContext().getAssets(), "animeace2_ital.ttf");
        paint.setTypeface(myFont);
        paint.setTextSize(80);
        canvas.drawText("This is a New Font!!!", 10, 400, paint);
        canvas.drawText("Have Fun!!!", 10, 800, paint);
    }
}
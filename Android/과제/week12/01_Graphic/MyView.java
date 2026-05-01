package com.example.a01_graphic;

import android.content.Context;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Paint;
import android.view.View;

class MyView extends View {
    public MyView(Context context) {
        super(context);
        setBackgroundColor(Color.BLUE); // 배경색 파랑
    }

    @Override
    protected void onDraw(Canvas canvas) {
        Paint paint = new Paint();
        paint.setColor(Color.YELLOW); // 펜 색상 노랑
        paint.setStrokeWidth(20);     // 선 굵기

        // 선 그리기 (시작x, 시작y, 끝x, 끝y)
        canvas.drawLine(100, 100, 700, 100, paint);

        // 사각형 그리기 (왼쪽, 위, 오른쪽, 아래)
        canvas.drawRect(100, 300, 700, 700, paint);

        // 원 그리기 (중심x, 중심y, 반지름)
        canvas.drawCircle(300, 1200, 200, paint);

        // 텍스트 그리기
        paint.setTextSize(80);
        canvas.drawText("This is a test.", 100, 900, paint);
    }
}
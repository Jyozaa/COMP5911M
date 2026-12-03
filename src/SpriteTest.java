import static org.hamcrest.CoreMatchers.is;
import static org.hamcrest.CoreMatchers.sameInstance;
import static org.hamcrest.MatcherAssert.assertThat;

import java.awt.Color;
import java.awt.Graphics;
import java.awt.image.BufferedImage;
import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

import org.junit.Before;
import org.junit.Test;

/**
 * Coursework Q1.2: automated Sprite tests using JUnit 4 and in-memory images.
 * Assume ordinary coordinates/sizes without int overflow; no display is required.
 * Fresh fixtures keep movement tests independent of execution order.
 */
public class SpriteTest{
    private Sprite testSprite;

    @Before
    public void setUp(){
        testSprite = new Sprite(null, 0, 0, 10, 10);
    }

    @Test
    public void creation(){
        BufferedImage img = new BufferedImage(2, 2, BufferedImage.TYPE_INT_ARGB);
        testSprite = new Sprite(img, -3, 5, 7, 9);
        assertThat(testSprite.img, sameInstance(img));
        assertThat(testSprite.topLeftX, is(-3));
        assertThat(testSprite.topLeftY, is(5));
        assertThat(testSprite.width, is(7));
        assertThat(testSprite.height, is(9));
    }

    @Test
    public void shift(){
        testSprite.shift(5, -5);
        checkPosition(5, -5);
    }

    @Test
    public void oppositeShift(){
        testSprite.shift(-5, 5);
        checkPosition(-5, 5);
    }

    @Test
    public void shiftFromPosition(){
        BufferedImage img = new BufferedImage(2, 2, BufferedImage.TYPE_INT_ARGB);
        testSprite = new Sprite(img, -3, 5, 7, 9);
        testSprite.shift(5, -9);
        assertThat(testSprite.topLeftX, is(2));
        assertThat(testSprite.topLeftY, is(-4));
        assertThat(testSprite.width, is(7));
        assertThat(testSprite.height, is(9));
        assertThat(testSprite.img, sameInstance(img));
    }

    @Test
    public void horizontalShift(){
        testSprite.shift(4, 0);
        checkPosition(4, 0);
    }

    @Test
    public void verticalShift(){
        testSprite.shift(0, -4);
        checkPosition(0, -4);
    }

    @Test
    public void zeroShift(){
        testSprite.shift(0, 0);
        checkPosition(0, 0);
    }

    @Test
    public void repeatedShift(){
        testSprite.shift(5, -5);
        testSprite.shift(-2, 8);
        checkPosition(3, 3);
        assertThat(testSprite.bottomRightX(), is(13));
        assertThat(testSprite.bottomRightY(), is(13));
    }

    @Test
    public void shiftedIntersection(){
        Rectangle box0 = new Rectangle(0, 15, 10, 10);
        assertThat(testSprite.intersects(box0), is(false));
        assertThat(box0.intersects(testSprite), is(false));
        testSprite.shift(0, 10);
        assertThat(testSprite.intersects(box0), is(true));
        assertThat(box0.intersects(testSprite), is(true));
    }

    @Test
    public void drawing(){
        BufferedImage img = new BufferedImage(1, 1, BufferedImage.TYPE_INT_ARGB);
        img.setRGB(0, 0, Color.RED.getRGB());
        testSprite = new Sprite(img, 2, 3, 4, 5);
        testSprite.shift(3, 2);
        BufferedImage canvas = new BufferedImage(12, 12, BufferedImage.TYPE_INT_ARGB);
        Graphics g = canvas.getGraphics();
        try{
            testSprite.draw(g);
        }finally{
            g.dispose();
        }
        assertThat(canvas.getRGB(5, 5), is(Color.RED.getRGB()));
        assertThat(canvas.getRGB(8, 9), is(Color.RED.getRGB()));
        assertThat(canvas.getRGB(4, 5), is(0));
        assertThat(canvas.getRGB(5, 4), is(0));
        assertThat(canvas.getRGB(9, 5), is(0));
        assertThat(canvas.getRGB(5, 10), is(0));
    }

    @Test
    public void demonstrationOutput(){
        ByteArrayOutputStream output = new ByteArrayOutputStream();
        PrintStream original = System.out;
        PrintStream captured = new PrintStream(output);
        try{
            System.setOut(captured);
            Sprite.main(new String[0]);
        }finally{
            System.setOut(original);
            captured.close();
        }
        assertThat(output.toString(), is("Test sprite" + System.lineSeparator()
                                        + "Sprite test pass" + System.lineSeparator()));
    }

    // Coursework Q1.2: assert both axes and that movement preserves size.
    private void checkPosition(int x, int y){
        assertThat(testSprite.topLeftX, is(x));
        assertThat(testSprite.topLeftY, is(y));
        assertThat(testSprite.width, is(10));
        assertThat(testSprite.height, is(10));
    }
}

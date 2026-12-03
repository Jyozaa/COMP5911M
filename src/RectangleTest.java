import static org.hamcrest.CoreMatchers.is;
import static org.hamcrest.MatcherAssert.assertThat;

import org.junit.Before;
import org.junit.Test;

/**
 * Coursework Q1.2: automated Rectangle tests, separate from the demonstrations.
 * Assume ordinary screen coordinates and non-negative sizes without int overflow.
 * Each test arranges a fresh fixture, acts on it and asserts the expected result.
 */
public class RectangleTest{
    private Rectangle box0;

    @Before
    public void setUp(){
        box0 = new Rectangle(0, 0, 10, 10);
    }

    @Test
    public void creation(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.topLeftX, is(-3));
        assertThat(box1.topLeftY, is(5));
        assertThat(box1.width, is(7));
        assertThat(box1.height, is(9));
    }

    @Test
    public void bottomRightCorner(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.bottomRightX(), is(4));
        assertThat(box1.bottomRightY(), is(14));
    }

    @Test
    public void rangeInside(){
        assertThat(box0.valueInRange(0, -5, 5), is(true));
    }

    @Test
    public void rangeBounds(){
        assertThat(box0.valueInRange(-5, -5, 5), is(true));
        assertThat(box0.valueInRange(5, -5, 5), is(true));
    }

    @Test
    public void rangeOutside(){
        assertThat(box0.valueInRange(-6, -5, 5), is(false));
        assertThat(box0.valueInRange(6, -5, 5), is(false));
    }

    @Test
    public void intersection(){
        box0 = new Rectangle(0, 5, 10, 5);
        checkIntersection(new Rectangle(0, 0, 10, 10), true);
    }

    @Test
    public void partialVerticalOverlap(){
        checkIntersection(new Rectangle(0, 5, 10, 10), true);
    }

    @Test
    public void partialHorizontalOverlap(){
        checkIntersection(new Rectangle(5, 0, 10, 10), true);
    }

    @Test
    public void crossIntersection(){
        box0 = new Rectangle(0, 4, 10, 2);
        checkIntersection(new Rectangle(4, 0, 2, 10), true);
    }

    @Test
    public void smallIntersection(){
        checkIntersection(new Rectangle(9, 9, 10, 10), true);
    }

    @Test
    public void containment(){
        checkIntersection(new Rectangle(2, 2, 3, 3), true);
    }

    @Test
    public void identicalRectangles(){
        checkIntersection(new Rectangle(0, 0, 10, 10), true);
    }

    @Test
    public void separateHorizontally(){
        checkIntersection(new Rectangle(11, 0, 10, 10), false);
        checkIntersection(new Rectangle(-11, 0, 10, 10), false);
    }

    @Test
    public void separateVertically(){
        checkIntersection(new Rectangle(0, 11, 10, 10), false);
        checkIntersection(new Rectangle(0, -11, 10, 10), false);
    }

    @Test
    public void horizontalEdge(){
        checkIntersection(new Rectangle(10, 0, 10, 10), true);
        checkIntersection(new Rectangle(-10, 0, 10, 10), true);
    }

    @Test
    public void verticalEdge(){
        checkIntersection(new Rectangle(0, 10, 10, 10), true);
        checkIntersection(new Rectangle(0, -10, 10, 10), true);
    }

    @Test
    public void corner(){
        checkIntersection(new Rectangle(10, 10, 10, 10), true);
        checkIntersection(new Rectangle(-10, -10, 10, 10), true);
    }

    @Test
    public void negativeCoordinates(){
        box0 = new Rectangle(-10, -10, 8, 8);
        checkIntersection(new Rectangle(-5, -5, 8, 8), true);
        checkIntersection(new Rectangle(-1, -5, 8, 8), false);
    }

    @Test
    public void stringConversion(){
        Rectangle box1 = new Rectangle(-3, 5, 7, 9);
        assertThat(box1.toString(), is("<-3, 5, 7, 9>"));
    }

    // Coursework Q1.2: every intersection scenario also checks symmetry.
    private void checkIntersection(Rectangle box1, boolean expected){
        assertThat("box0 intersects box1", box0.intersects(box1), is(expected));
        assertThat("box1 intersects box0", box1.intersects(box0), is(expected));
    }
}
